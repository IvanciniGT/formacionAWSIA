"""Comprueba, paso a paso, que el agente de WhatsApp funciona de verdad en la cuenta.

    python3 infra/verificar_whatsapp.py preparar      # permisos, bucket, datos, audios y agente
    python3 infra/verificar_whatsapp.py paso 1        # ejecuta un paso de la guía (1 a 8)
    python3 infra/verificar_whatsapp.py todo          # preparar + los ocho pasos

Cada paso añade una skill y prueba los mensajes que la necesitan, igual que harán
los alumnos. Las skills se pasan en cada invocación, así que el agente no se
modifica entre pasos. Al final de cada mensaje se descarga `informe.json` del
bucket y se compara la decisión con whatsapp/soluciones.json.

Las skills se cargan de GitHub: hay que haber hecho `git push` antes.
"""
import json
import sys
import time

from botocore.exceptions import ClientError

import comun as c
from probar import buscar_agente, tramitar

W = c.LAB / "whatsapp"
REGION_BUCKET = c.REGION_SERVICIOS_IA  # Transcribe y Rekognition leen de S3 en su misma región

# (skills acumuladas hasta ese paso, mensajes a probar, ¿texto pegado en el chat?, decisiones esperadas distintas de la solución final)
PASOS = {
    1: ("Texto en español pegado en el chat, sin bucket", ["atender-parte"], ["wa-01", "wa-02"], True, {}),
    2: ("El mensaje llega como ficheros en el bucket", ["atender-parte"], ["wa-01", "wa-02", "wa-03"], False,
        {"wa-03": "ACEPTAR"}),  # sin base de datos nadie detecta que el coche no es suyo
    3: ("Contraste con la base de datos de clientes", ["atender-parte", "contrastar-cliente"], ["wa-03", "wa-02", "wa-01"], False, {}),
    4: ("Otro idioma (Translate)", ["atender-parte", "contrastar-cliente", "traducir"], ["wa-04"], False, {}),
    5: ("Nota de voz (Transcribe)", ["atender-parte", "contrastar-cliente", "traducir", "transcribir-audio"], ["wa-05"], False, {}),
    6: ("Respuesta hablada (Polly)", ["atender-parte", "contrastar-cliente", "traducir", "transcribir-audio", "responder-con-voz"],
        ["wa-05", "wa-08"], False, {}),
    7: ("Cliente enfadado (Comprehend)", ["atender-parte", "contrastar-cliente", "traducir", "transcribir-audio", "responder-con-voz", "medir-enfado"],
        ["wa-06", "wa-01"], False, {}),
    8: ("Foto (Rekognition)", ["atender-parte", "contrastar-cliente", "traducir", "transcribir-audio", "responder-con-voz", "medir-enfado", "analizar-imagen"],
        ["wa-07"], False, {}),
}


def preparar(s, cuenta):
    iam, s3 = s.client("iam"), s.client("s3", region_name=REGION_BUCKET)
    iam.put_role_policy(RoleName=c.ROL_HARNESS, PolicyName=c.POLITICA_SERVICIOS, PolicyDocument=json.dumps(c.politica_servicios()))
    print(f"  política {c.POLITICA_SERVICIOS} puesta en el rol {c.ROL_HARNESS}")

    bucket = c.bucket_whatsapp(cuenta)
    try:
        s3.create_bucket(Bucket=bucket, CreateBucketConfiguration={"LocationConstraint": REGION_BUCKET})
        print(f"  bucket {bucket}: creado en {REGION_BUCKET}")
    except ClientError as e:
        if e.response["Error"]["Code"] != "BucketAlreadyOwnedByYou":
            raise
        print(f"  bucket {bucket}: ya existía")
    s3.upload_file(str(W / "bbdd" / "clientes.json"), bucket, "bbdd/clientes.json")
    polly = s.client("polly", region_name=c.REGION_SERVICIOS_IA)
    for carpeta in sorted((W / "entrada").iterdir()):
        for fichero in sorted(carpeta.iterdir()):
            if fichero.name == "guion-audio.json":
                # El guion no se sube: el agente tiene que trabajar con lo que oye.
                guion = json.loads(fichero.read_text(encoding="utf-8"))
                audio = polly.synthesize_speech(Text=guion["texto"], OutputFormat="mp3", VoiceId=guion["voz"],
                                                Engine="neural", LanguageCode=guion["idioma"])["AudioStream"].read()
                s3.put_object(Bucket=bucket, Key=f"entrada/{carpeta.name}/audio.mp3", Body=audio, ContentType="audio/mpeg")
            else:
                s3.upload_file(str(fichero), bucket, f"entrada/{carpeta.name}/{fichero.name}")
    print("  mensajes, audios y base de datos subidos")

    ac = s.client("bedrock-agentcore-control")
    rol = iam.get_role(RoleName=c.ROL_HARNESS)["Role"]["Arn"]
    configuracion = {
        "model": {"bedrockModelConfig": {"modelId": c.MODELO, "temperature": 0.0}},
        "systemPrompt": [{"text": (W / "prompt_sistema.md").read_text(encoding="utf-8").replace("{bucket}", bucket)}],
        "maxIterations": 40, "timeoutSeconds": 600,
    }
    # Con la memoria gestionada (el valor por defecto) el agente mezcla conversaciones:
    # se le pidió wa-01 y atendió wa-03, que era el mensaje de la sesión anterior.
    sin_memoria = {"disabled": {}}
    existente = next((h for h in ac.list_harnesses(maxResults=100).get("harnesses", []) if h["harnessName"] == c.HARNESS_WHATSAPP), None)
    if existente:
        harness_id = existente["harnessId"]
        ac.update_harness(harnessId=harness_id, executionRoleArn=rol, memory={"optionalValue": sin_memoria}, **configuracion)
    else:
        harness_id = ac.create_harness(harnessName=c.HARNESS_WHATSAPP, executionRoleArn=rol, memory=sin_memoria, **configuracion)["harness"]["harnessId"]
    c.esperar(f"agente {c.HARNESS_WHATSAPP}", lambda: ac.get_harness(harnessId=harness_id)["harness"], segundos=600)
    time.sleep(8)  # la política nueva del rol tarda unos segundos en propagarse


def paso(s, cuenta, numero):
    titulo, skills, mensajes, pegado, excepciones = PASOS[numero]
    soluciones = {x["mensaje"]: x for x in json.loads((W / "soluciones.json").read_text(encoding="utf-8"))}
    bucket = c.bucket_whatsapp(cuenta)
    s3 = s.client("s3", region_name=REGION_BUCKET)
    arn = buscar_agente(s, c.HARNESS_WHATSAPP)
    cliente = s.client("bedrock-agentcore")
    config_skills = [{"git": {"url": c.REPO_SKILLS, "path": f"{c.RUTA_SKILLS_WHATSAPP}/{nombre}"}} for nombre in skills]
    print(f"\n######## PASO {numero}. {titulo}\n######## skills: {', '.join(skills)}")
    resultados = []
    for mensaje in mensajes:
        esperado = excepciones.get(mensaje, soluciones[mensaje]["decision"])
        if pegado:
            texto = (W / "entrada" / mensaje / "mensaje.txt").read_text(encoding="utf-8").strip()
            peticion = f"Atiende este mensaje de WhatsApp de un cliente:\n\n{texto}"
        else:
            peticion = f"Atiende el mensaje {mensaje}."
            for clave in ("informe.json", "respuesta.txt", "respuesta.mp3"):
                s3.delete_object(Bucket=bucket, Key=f"salida/{mensaje}/{clave}")  # que no cuente un resultado anterior
        print(f"\n=== {mensaje} (se espera {esperado}): {peticion[:90]}")
        tramitar(cliente, arn, peticion, skills=config_skills)
        if pegado:
            resultados.append((mensaje, esperado, "mirar la respuesta de arriba", None))
            continue
        try:
            informe = json.loads(s3.get_object(Bucket=bucket, Key=f"salida/{mensaje}/informe.json")["Body"].read())
            respuesta = s3.get_object(Bucket=bucket, Key=f"salida/{mensaje}/respuesta.txt")["Body"].read().decode("utf-8").strip()
        except ClientError as e:
            resultados.append((mensaje, esperado, f"SIN FICHEROS DE SALIDA ({e.response['Error']['Code']})", False))
            continue
        hay_audio = "Contents" in s3.list_objects_v2(Bucket=bucket, Prefix=f"salida/{mensaje}/respuesta.mp3")
        debe_haber_audio = soluciones[mensaje]["canal"] == "audio" and "responder-con-voz" in skills
        correcto = informe.get("decision") == esperado and hay_audio == debe_haber_audio
        if "traducir" in skills or "transcribir-audio" in skills:
            correcto = correcto and str(informe.get("idioma", ""))[:2] == soluciones[mensaje]["idioma"]
        print(f"  informe: {json.dumps(informe, ensure_ascii=False)}\n  respuesta.txt: {respuesta}\n  respuesta.mp3: {'sí' if hay_audio else 'no'}")
        resultados.append((mensaje, esperado, f"{informe.get('decision')} · idioma {informe.get('idioma')} · audio {'sí' if hay_audio else 'no'}", correcto))
    print(f"\n-------- Resultado del paso {numero}")
    for mensaje, esperado, obtenido, correcto in resultados:
        marca = "·" if correcto is None else ("✓" if correcto else "✗")
        print(f"  {marca} {mensaje}: esperado {esperado} → {obtenido}")
    return all(r[3] is not False for r in resultados)


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("preparar", "paso", "todo"):
        raise SystemExit(__doc__)
    s, cuenta = c.sesion()
    if sys.argv[1] in ("preparar", "todo"):
        preparar(s, cuenta)
    numeros = list(PASOS) if sys.argv[1] == "todo" else [int(n) for n in sys.argv[2:]] if sys.argv[1] == "paso" else []
    bien = [paso(s, cuenta, n) for n in numeros]
    if numeros:
        print("\nPasos correctos:", [n for n, b in zip(numeros, bien) if b], "· con fallos:", [n for n, b in zip(numeros, bien) if not b])


if __name__ == "__main__":
    main()
