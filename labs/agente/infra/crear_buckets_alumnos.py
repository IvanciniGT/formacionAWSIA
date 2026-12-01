"""Crea y carga el bucket de la práctica de WhatsApp de cada alumno. Lo lanza el formador.

    python3 infra/crear_buckets_alumnos.py                 # alumno1 a alumno12
    python3 infra/crear_buckets_alumnos.py alumno3 alumno7 # solo esos
    python3 infra/crear_buckets_alumnos.py --con-audios    # además, las notas de voz ya generadas

Cada bucket se llama curso-ia-agente-<alumno>-<cuenta> y está en Irlanda: el rol de
los agentes solo tiene permiso sobre ese prefijo, y Transcribe y Rekognition leen
de S3 en su misma región. Se puede repetir: lo que existe se reutiliza y los
ficheros de entrada se vuelven a subir. No toca la carpeta salida/ de nadie.
"""
import json
import sys

from botocore.exceptions import ClientError

import comun as c

W = c.LAB / "whatsapp"
REGION_BUCKET = c.REGION_SERVICIOS_IA
ALUMNOS = [f"alumno{n}" for n in range(1, 13)]


def main():
    argumentos = [a for a in sys.argv[1:] if not a.startswith("--")]
    con_audios = "--con-audios" in sys.argv
    alumnos = argumentos or ALUMNOS
    s, cuenta = c.sesion()
    s3 = s.client("s3", region_name=REGION_BUCKET)

    audios = {}
    if con_audios:
        # Los audios son iguales para todos: se generan una vez con Polly y se reparten.
        polly = s.client("polly", region_name=c.REGION_SERVICIOS_IA)
        for guion in sorted((W / "entrada").glob("*/guion-audio.json")):
            g = json.loads(guion.read_text(encoding="utf-8"))
            audios[guion.parent.name] = polly.synthesize_speech(
                Text=g["texto"], OutputFormat="mp3", VoiceId=g["voz"], Engine="neural", LanguageCode=g["idioma"])["AudioStream"].read()

    for alumno in alumnos:
        bucket = c.bucket_whatsapp(cuenta, alumno)
        try:
            s3.create_bucket(Bucket=bucket, CreateBucketConfiguration={"LocationConstraint": REGION_BUCKET})
            estado = "creado"
        except ClientError as e:
            if e.response["Error"]["Code"] != "BucketAlreadyOwnedByYou":
                print(f"  {bucket}: ERROR {e.response['Error']['Code']}")
                continue
            estado = "ya existía"
        subidos = 0
        for fichero in sorted((W / "entrada").glob("*/*")):
            if fichero.name == "guion-audio.json":
                continue  # el guion es la solución de la transcripción: no se reparte
            s3.upload_file(str(fichero), bucket, f"entrada/{fichero.parent.name}/{fichero.name}")
            subidos += 1
        s3.upload_file(str(W / "bbdd" / "clientes.json"), bucket, "bbdd/clientes.json")
        for mensaje, audio in audios.items():
            s3.put_object(Bucket=bucket, Key=f"entrada/{mensaje}/audio.mp3", Body=audio, ContentType="audio/mpeg")
        print(f"  {bucket}: {estado} · {subidos} ficheros de entrada + clientes.json" + (f" + {len(audios)} audios" if audios else ""))


if __name__ == "__main__":
    main()
