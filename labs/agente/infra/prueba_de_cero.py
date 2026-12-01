"""Prueba completa «de cero»: crea un agente nuevo como lo haría un alumno, lo prueba y lo borra.

    python3 infra/prueba_de_cero.py crear     # rol nuevo, bucket de prueba, datos, audios y agente
    python3 infra/prueba_de_cero.py probar    # los ocho casos, en paralelo
    python3 infra/prueba_de_cero.py probar wa-03 wa-08
    python3 infra/prueba_de_cero.py borrar    # no deja nada de la prueba en la cuenta

Sigue notas/datos-agentes.md: agente nuevo, rol nuevo con la política del paso 4,
memoria desactivada y las skills de la carpeta skills/ de la raíz del repositorio,
cargadas desde GitHub (hay que haber hecho `git push`).
"""
import json
import re
import sys
import time
import uuid
from concurrent.futures import ThreadPoolExecutor

from botocore.config import Config
from botocore.exceptions import ClientError

import comun as c

NOMBRE = "agente_whatsapp_prueba"
ROL = "agente-whatsapp-prueba"
RAIZ = c.LAB.parent.parent
W = c.LAB / "whatsapp"
IRLANDA = c.REGION_SERVICIOS_IA
# Las siete skills definidas en notas/dia5.md: casos de texto, sin base de datos, audio ni fotos.
SKILLS = ["coordinar-trabajo", "obtener-datos-caso", "traducir", "medir-enfado",
          "extraer-datos-de-un-texto", "componer-mensaje-de-respuesta", "guardar-datos-caso"]
CASOS = ["wa-01", "wa-02", "wa-03", "wa-04"]
# Sin base de datos de clientes nadie puede saber que en wa-03 el coche no es suyo.
SIN_BBDD = {"wa-03": "ACEPTAR"}
BBDD = "curso-ia-agente-bbdd-{cuenta}"


def politica_base(cuenta):
    """La que crea la consola para un harness: solo lo necesario para que el agente arranque."""
    r = c.REGION
    return {"Version": "2012-10-17", "Statement": [
        {"Effect": "Allow", "Action": ["bedrock:InvokeModel", "bedrock:InvokeModelWithResponseStream"],
         "Resource": ["arn:aws:bedrock:*::foundation-model/*", f"arn:aws:bedrock:{r}:{cuenta}:*"]},
        {"Effect": "Allow", "Action": ["ecr-public:GetAuthorizationToken", "sts:GetServiceBearerToken", "ecr:GetAuthorizationToken"], "Resource": "*"},
        {"Effect": "Allow", "Action": ["ecr:BatchGetImage", "ecr:GetDownloadUrlForLayer", "ecr:BatchCheckLayerAvailability"],
         "Resource": f"arn:aws:ecr:{r}:*:repository/harness-*"},
        {"Effect": "Allow", "Action": ["xray:PutTraceSegments", "xray:PutTelemetryRecords", "xray:GetSamplingRules", "xray:GetSamplingTargets"], "Resource": "*"},
        {"Effect": "Allow", "Action": ["logs:CreateLogGroup", "logs:DescribeLogStreams", "logs:CreateLogStream", "logs:PutLogEvents"],
         "Resource": [f"arn:aws:logs:{r}:{cuenta}:log-group:/aws/bedrock-agentcore/runtimes/*",
                      f"arn:aws:logs:{r}:{cuenta}:log-group:/aws/bedrock-agentcore/runtimes/*:log-stream:*"]},
        {"Effect": "Allow", "Action": "logs:DescribeLogGroups", "Resource": f"arn:aws:logs:{r}:{cuenta}:log-group:*"},
        {"Effect": "Allow", "Action": "logs:PutResourcePolicy",
         "Resource": f"arn:aws:logs:{r}:{cuenta}:log-group:/aws/bedrock-agentcore/runtimes/harness_{NOMBRE}-*"},
        {"Effect": "Allow", "Action": "cloudwatch:PutMetricData", "Resource": "*",
         "Condition": {"StringEquals": {"cloudwatch:namespace": "bedrock-agentcore"}}},
        {"Effect": "Allow", "Action": ["bedrock-agentcore:GetWorkloadAccessToken", "bedrock-agentcore:GetWorkloadAccessTokenForJWT"],
         "Resource": [f"arn:aws:bedrock-agentcore:{r}:{cuenta}:workload-identity-directory/default",
                      f"arn:aws:bedrock-agentcore:{r}:{cuenta}:workload-identity-directory/default/workload-identity/harness_{NOMBRE}-*"]},
    ]}


def politica_paso_4(bucket, cuenta):
    """Exactamente el JSON del paso 4 de notas/datos-agentes.md, con el bucket de la prueba."""
    bbdd = BBDD.format(cuenta=cuenta)
    return {"Version": "2012-10-17", "Statement": [
        {"Sid": "ServiciosDeIA", "Effect": "Allow", "Resource": "*", "Action": [
            "translate:TranslateText", "comprehend:DetectDominantLanguage", "comprehend:DetectSentiment", "polly:SynthesizeSpeech",
            "transcribe:StartTranscriptionJob", "transcribe:GetTranscriptionJob", "rekognition:DetectLabels", "rekognition:DetectText"]},
        {"Sid": "BucketsDeLaPractica", "Effect": "Allow",
         "Action": ["s3:GetObject", "s3:PutObject", "s3:ListBucket", "s3:GetBucketLocation"],
         "Resource": [f"arn:aws:s3:::{bucket}", f"arn:aws:s3:::{bucket}/*", f"arn:aws:s3:::{bbdd}", f"arn:aws:s3:::{bbdd}/*"]},
    ]}


def crear(s, cuenta):
    bucket = c.bucket_whatsapp(cuenta, "prueba")
    iam, s3 = s.client("iam"), s.client("s3", region_name=IRLANDA)
    confianza = {"Version": "2012-10-17", "Statement": [{
        "Effect": "Allow", "Principal": {"Service": "bedrock-agentcore.amazonaws.com"}, "Action": "sts:AssumeRole",
        "Condition": {"StringEquals": {"aws:SourceAccount": cuenta},
                      "ArnLike": {"aws:SourceArn": f"arn:aws:bedrock-agentcore:{c.REGION}:{cuenta}:*"}}}]}
    try:
        rol = iam.create_role(RoleName=ROL, AssumeRolePolicyDocument=json.dumps(confianza), Description="Prueba de cero del agente de WhatsApp")["Role"]["Arn"]
        nuevo = True
    except ClientError as e:
        if e.response["Error"]["Code"] != "EntityAlreadyExists":
            raise
        rol, nuevo = iam.get_role(RoleName=ROL)["Role"]["Arn"], False
    iam.put_role_policy(RoleName=ROL, PolicyName="base-harness", PolicyDocument=json.dumps(politica_base(cuenta)))
    iam.put_role_policy(RoleName=ROL, PolicyName="agente-whatsapp", PolicyDocument=json.dumps(politica_paso_4(bucket, cuenta)))
    print(f"  rol {ROL}: {'creado' if nuevo else 'ya existía'}")

    try:
        s3.create_bucket(Bucket=bucket, CreateBucketConfiguration={"LocationConstraint": IRLANDA})
    except ClientError as e:
        if e.response["Error"]["Code"] != "BucketAlreadyOwnedByYou":
            raise
    polly = s.client("polly", region_name=IRLANDA)
    for fichero in sorted((W / "entrada").glob("*/*")):
        if fichero.name == "guion-audio.json":
            g = json.loads(fichero.read_text(encoding="utf-8"))
            audio = polly.synthesize_speech(Text=g["texto"], OutputFormat="mp3", VoiceId=g["voz"], Engine="neural", LanguageCode=g["idioma"])["AudioStream"].read()
            s3.put_object(Bucket=bucket, Key=f"entrada/{fichero.parent.name}/audio.mp3", Body=audio)
        else:
            s3.upload_file(str(fichero), bucket, f"entrada/{fichero.parent.name}/{fichero.name}")
    print(f"  bucket {bucket}: casos y audios cargados")

    if nuevo:
        time.sleep(10)
    ac = s.client("bedrock-agentcore-control")
    instrucciones = (RAIZ / "agente.md").read_text(encoding="utf-8").replace("curso-ia-agente-alumnoN-820634527231", bucket)
    configuracion = {
        "model": {"bedrockModelConfig": {"modelId": c.MODELO, "temperature": 0.0}},
        "systemPrompt": [{"text": instrucciones}],
        "skills": [{"git": {"url": c.REPO_SKILLS, "path": f"skills/{n}"}} for n in SKILLS],
    }
    existente = next((h for h in ac.list_harnesses(maxResults=100).get("harnesses", []) if h["harnessName"] == NOMBRE), None)
    if existente:
        hid = existente["harnessId"]
        ac.update_harness(harnessId=hid, executionRoleArn=rol, memory={"optionalValue": {"disabled": {}}}, **configuracion)
    else:
        hid = ac.create_harness(harnessName=NOMBRE, executionRoleArn=rol, memory={"disabled": {}}, **configuracion)["harness"]["harnessId"]
    c.esperar(f"agente {NOMBRE}", lambda: ac.get_harness(harnessId=hid)["harness"], segundos=600)
    (c.LAB / "infra" / ".prueba_de_cero.json").write_text(json.dumps({"inicio": time.time()}))


def atender(s, cuenta, arn, caso):
    """Invoca al agente con un caso y devuelve el rastro resumido de herramientas."""
    cliente = s.client("bedrock-agentcore", config=Config(read_timeout=600, retries={"max_attempts": 1}))
    pasos, uso, parada, texto = [], [0, 0], "", ""
    try:
        r = cliente.invoke_harness(harnessArn=arn, runtimeSessionId=str(uuid.uuid4()),
                                   messages=[{"role": "user", "content": [{"text": f"Atiende el caso {caso}"}]}])
        nombre, args = None, ""
        for ev in r["stream"]:
            if "contentBlockStart" in ev and "toolUse" in ev["contentBlockStart"]["start"]:
                nombre, args = ev["contentBlockStart"]["start"]["toolUse"]["name"], ""
            elif "contentBlockDelta" in ev:
                d = ev["contentBlockDelta"]["delta"]
                if "toolUse" in d:
                    args += d["toolUse"]["input"]
                elif "text" in d:
                    texto += d["text"]
                elif "toolResult" in d:
                    for t in d["toolResult"]:
                        if '"exit_code": 0' not in (t.get("text") or '"exit_code": 0') and "exit_code" in (t.get("text") or ""):
                            pasos.append("   ! " + (t.get("text") or "")[:400])
            elif "contentBlockStop" in ev and nombre:
                pasos.append(f"{nombre}({args[:150]})")
                nombre = None
            elif "messageStop" in ev:
                parada = ev["messageStop"]["stopReason"]
            elif "metadata" in ev:
                uso[0] += ev["metadata"]["usage"]["inputTokens"]; uso[1] += ev["metadata"]["usage"]["outputTokens"]
            else:
                for k in ("validationException", "internalServerException", "runtimeClientError"):
                    if k in ev:
                        pasos.append(f"   ! {k}: {ev[k].get('message')}")
    except Exception as e:  # el fallo de un caso no debe tumbar los demás
        pasos.append(f"   ! excepción: {str(e)[:300]}")
    return caso, pasos, uso, parada, texto


def probar(s, cuenta, casos):
    bucket = c.bucket_whatsapp(cuenta, "prueba")
    s3 = s.client("s3", region_name=IRLANDA)
    comprehend = s.client("comprehend", region_name=IRLANDA)
    ac = s.client("bedrock-agentcore-control")
    arn = next(h["arn"] for h in ac.list_harnesses(maxResults=100)["harnesses"] if h["harnessName"] == NOMBRE)
    soluciones = {x["mensaje"]: x for x in json.loads((W / "soluciones.json").read_text(encoding="utf-8"))}
    casos = casos or CASOS
    for caso, decision in SIN_BBDD.items():
        soluciones[caso] = dict(soluciones[caso], decision=decision)
    for caso in casos:
        for clave in ("informe.json", "respuesta.txt", "respuesta.mp3", "transcripcion.json"):
            s3.delete_object(Bucket=bucket, Key=f"salida/{caso}/{clave}")
    with ThreadPoolExecutor(max_workers=8) as hilos:
        resultados = list(hilos.map(lambda caso: atender(s, cuenta, arn, caso), casos))

    resumen = []
    for caso, pasos, uso, parada, texto in resultados:
        esperado = soluciones[caso]
        print(f"\n=== {caso}  (esperado: {esperado['decision']}, idioma {esperado['idioma']}, canal {esperado['canal']})")
        for p in pasos:
            print("  → " + p)
        print(f"  [{parada} · {uso[0]} tokens de entrada, {uso[1]} de salida · {sum(1 for p in pasos if not p.startswith('   !'))} herramientas]")
        fallos = []
        try:
            informe = json.loads(s3.get_object(Bucket=bucket, Key=f"salida/{caso}/informe.json")["Body"].read())
            respuesta = s3.get_object(Bucket=bucket, Key=f"salida/{caso}/respuesta.txt")["Body"].read().decode("utf-8").strip()
        except Exception as e:
            print(f"  SIN FICHEROS DE SALIDA: {str(e)[:120]}\n  texto final: {texto[-300:]}")
            resumen.append((caso, False, ["no hay ficheros de salida"]))
            continue
        print(f"  informe: {json.dumps(informe, ensure_ascii=False)}\n  respuesta: {respuesta}")
        if informe.get("decision") != esperado["decision"]:
            fallos.append(f"decisión {informe.get('decision')}")
        if str(informe.get("idioma", ""))[:2] != esperado["idioma"]:
            fallos.append(f"idioma del informe {informe.get('idioma')}")
        # El idioma se comprueba sobre el texto de la respuesta, no sobre lo que el agente dice que ha hecho.
        idioma_respuesta = comprehend.detect_dominant_language(Text=respuesta)["Languages"][0]["LanguageCode"]
        if idioma_respuesta != esperado["idioma"]:
            fallos.append(f"la respuesta está en {idioma_respuesta}")
        hay_audio = "Contents" in s3.list_objects_v2(Bucket=bucket, Prefix=f"salida/{caso}/respuesta.mp3")
        if hay_audio != (esperado["canal"] == "audio"):
            fallos.append("sobra el audio" if hay_audio else "falta el audio")
        if informe.get("errores"):
            fallos.append(f"errores declarados: {informe['errores']}")
        resumen.append((caso, not fallos, fallos))
    print("\n-------- RESUMEN")
    for caso, bien, fallos in resumen:
        print(f"  {'✓' if bien else '✗'} {caso}" + ("" if bien else "  " + "; ".join(str(f) for f in fallos)))


def borrar(s, cuenta):
    bucket = c.bucket_whatsapp(cuenta, "prueba")
    ac, iam = s.client("bedrock-agentcore-control"), s.client("iam")
    estado = c.LAB / "infra" / ".prueba_de_cero.json"

    def intento(que, accion):
        try:
            accion(); print(f"  borrado: {que}")
        except ClientError as e:
            print(f"  {que}: {e.response['Error']['Code']}")

    for h in ac.list_harnesses(maxResults=100).get("harnesses", []):
        if h["harnessName"] == NOMBRE:
            intento(f"agente {NOMBRE}", lambda: ac.delete_harness(harnessId=h["harnessId"], deleteManagedMemory=True))
    def vaciar():
        b = s.resource("s3", region_name=IRLANDA).Bucket(bucket); b.objects.all().delete(); b.delete()
    intento(f"bucket {bucket}", vaciar)
    tr = s.client("transcribe", region_name=IRLANDA)
    token = {}
    while True:
        pagina = tr.list_transcription_jobs(JobNameContains="wa-0", MaxResults=100, **token)
        for j in pagina["TranscriptionJobSummaries"]:
            # Solo los trabajos cuyo audio estaba en el bucket de la prueba: los de los
            # alumnos y los de otras prácticas usan otros buckets y no se tocan.
            trabajo = tr.get_transcription_job(TranscriptionJobName=j["TranscriptionJobName"])["TranscriptionJob"]
            if f"s3://{bucket}/" in trabajo.get("Media", {}).get("MediaFileUri", ""):
                intento(f"trabajo de transcripción {j['TranscriptionJobName']}",
                        lambda j=j: tr.delete_transcription_job(TranscriptionJobName=j["TranscriptionJobName"]))
        if "NextToken" not in pagina:
            break
        token = {"NextToken": pagina["NextToken"]}
    logs = s.client("logs")
    for g in logs.describe_log_groups(logGroupNamePrefix=f"/aws/bedrock-agentcore/runtimes/harness_{NOMBRE}").get("logGroups", []):
        intento(f"registros {g['logGroupName']}", lambda g=g: logs.delete_log_group(logGroupName=g["logGroupName"]))
    def borrar_rol():
        for p in iam.list_role_policies(RoleName=ROL)["PolicyNames"]:
            iam.delete_role_policy(RoleName=ROL, PolicyName=p)
        iam.delete_role(RoleName=ROL)
    intento(f"rol {ROL}", borrar_rol)
    if estado.exists():
        estado.unlink()


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in ("crear", "probar", "borrar"):
        raise SystemExit(__doc__)
    sesion, cuenta = c.sesion()
    {"crear": lambda: crear(sesion, cuenta), "probar": lambda: probar(sesion, cuenta, sys.argv[2:]), "borrar": lambda: borrar(sesion, cuenta)}[sys.argv[1]]()
