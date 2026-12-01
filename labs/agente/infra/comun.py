"""Nombres y utilidades que comparten desplegar.py, probar.py, evaluar.py y limpiar.py.

Todos los recursos llevan el prefijo `agente-siniestros` para que se distingan de
lo que creen los alumnos y para que limpiar.py sepa exactamente qué es suyo.
"""
import json
import time
from pathlib import Path

import boto3

LAB = Path(__file__).resolve().parent.parent
FICHERO_DESPLIEGUE = LAB / "infra" / "despliegue.json"

# El agente vive en Estocolmo, como el resto de Bedrock en el curso. Textract y
# Rekognition no existen allí: la Lambda los llama en Irlanda.
REGION = "eu-north-1"
REGION_SERVICIOS_IA = "eu-west-1"

PREFIJO = "agente-siniestros"
TABLA_POLIZAS = f"{PREFIJO}-polizas"
TABLA_EXPEDIENTES = f"{PREFIJO}-expedientes"
TABLA_RESOLUCIONES = f"{PREFIJO}-resoluciones"
FUNCION = f"{PREFIJO}-herramientas"
ROL_LAMBDA = f"{PREFIJO}-lambda"
ROL_GATEWAY = f"{PREFIJO}-gateway"
ROL_HARNESS = f"{PREFIJO}-harness"
GATEWAY = PREFIJO
DESTINO = "siniestros"            # las herramientas se llaman siniestros___<nombre>
HERRAMIENTA_GATEWAY = "siniestros"  # nombre de la gateway dentro del harness
HARNESS_FORMADOR = "agente_siniestros_formador"
POLITICA_ALUMNOS = "curso-ia-aws-agente"
POLITICA_ALUMNOS_EXISTENTE = "curso-ia-aws"  # sirve para localizar el grupo de los alumnos

MODELO = "eu.amazon.nova-2-lite-v1:0"
REPO_SKILLS = "https://github.com/IvanciniGT/formacionAWSIA"
RUTA_SKILL = "labs/agente/skills/tramitar-siniestro"


def nombre_bucket(cuenta):
    return f"curso-ia-agente-{cuenta}"


def sesion():
    """Sesión de boto3 en la región del agente, mostrando con qué identidad se trabaja."""
    s = boto3.Session(region_name=REGION)
    identidad = s.client("sts").get_caller_identity()
    print(f"Cuenta {identidad['Account']} · {identidad['Arn']} · región {REGION}")
    return s, identidad["Account"]


def guardar_despliegue(datos):
    FICHERO_DESPLIEGUE.write_text(json.dumps(datos, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def leer_despliegue():
    if not FICHERO_DESPLIEGUE.exists():
        raise SystemExit("No encuentro infra/despliegue.json. Ejecuta antes infra/desplegar.py.")
    return json.loads(FICHERO_DESPLIEGUE.read_text(encoding="utf-8"))


def esperar(descripcion, consultar, listos=("READY",), fallidos=("FAILED", "CREATE_FAILED", "UPDATE_FAILED", "UPDATE_UNSUCCESSFUL"),
            segundos=300):
    """Consulta el estado de un recurso hasta que está listo. Devuelve la última respuesta."""
    limite = time.time() + segundos
    while True:
        respuesta = consultar()
        estado = respuesta.get("status")
        if estado in listos:
            print(f"  {descripcion}: {estado}")
            return respuesta
        if estado in fallidos:
            raise SystemExit(f"{descripcion} ha fallado: {estado} {respuesta.get('statusReasons') or respuesta.get('failureReason') or ''}")
        if time.time() > limite:
            raise SystemExit(f"{descripcion} sigue en {estado} tras {segundos} s.")
        time.sleep(4)


def prompt_sistema(tramitador):
    return (LAB / "infra" / "prompt_sistema.md").read_text(encoding="utf-8").replace("{tramitador}", tramitador)


# --------------------------------------------------------------------------
# Agente de WhatsApp (sin Lambdas: el agente llama a los servicios desde su consola)
# --------------------------------------------------------------------------
HARNESS_WHATSAPP = "agente_whatsapp_formador"
RUTA_SKILLS_WHATSAPP = "labs/agente/whatsapp/skills"
POLITICA_SERVICIOS = "servicios-enlatados"
# Todos los buckets de la práctica empiezan igual: así un único rol compartido puede
# leer y escribir en el de cada alumno sin tener que conocerlos de antemano.
PREFIJO_BUCKET_WHATSAPP = "curso-ia-agente-"


def bucket_whatsapp(cuenta, usuario="formador"):
    return f"{PREFIJO_BUCKET_WHATSAPP}{usuario}-{cuenta}"


def politica_servicios():
    """Lo que el agente puede hacer desde su consola con los servicios de IA y con S3.

    Va en una política aparte de la del harness para que se vea de un vistazo qué se
    le ha abierto para esta práctica. Solo operaciones de uso: nada de crear, borrar
    o configurar servicios.
    """
    return {"Version": "2012-10-17", "Statement": [
        {"Sid": "ServiciosDeIA", "Effect": "Allow", "Resource": "*", "Action": [
            "translate:TranslateText", "comprehend:DetectDominantLanguage", "comprehend:DetectSentiment",
            "comprehend:DetectEntities", "comprehend:DetectKeyPhrases",
            "polly:SynthesizeSpeech", "polly:DescribeVoices",
            "transcribe:StartTranscriptionJob", "transcribe:GetTranscriptionJob",
            "rekognition:DetectLabels", "rekognition:DetectText",
            "textract:DetectDocumentText", "textract:AnalyzeDocument", "textract:AnalyzeExpense"]},
        {"Sid": "BucketsDeLaPractica", "Effect": "Allow",
         "Action": ["s3:GetObject", "s3:PutObject", "s3:ListBucket", "s3:GetBucketLocation"],
         "Resource": [f"arn:aws:s3:::{PREFIJO_BUCKET_WHATSAPP}*", f"arn:aws:s3:::{PREFIJO_BUCKET_WHATSAPP}*/*"]},
    ]}
