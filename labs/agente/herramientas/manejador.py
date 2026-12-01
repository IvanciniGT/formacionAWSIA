"""Función Lambda con las cinco herramientas del agente de siniestros.

La Gateway de AgentCore invoca esta única función para todas las herramientas.
El `event` trae solo los argumentos; el nombre de la herramienta llega en el
contexto con la forma `<destino>___<herramienta>` (tres guiones bajos).

Cada herramienta es determinista: mismos argumentos, misma respuesta. El agente
decide CUÁNDO llamarlas y qué hacer con el resultado; lo que hacen por dentro no
depende de ningún modelo generativo.
"""
import json
import os
from datetime import datetime, timezone
from decimal import Decimal

import boto3

import logica

BUCKET = os.environ["BUCKET"]
TABLA_POLIZAS = os.environ["TABLA_POLIZAS"]
TABLA_EXPEDIENTES = os.environ["TABLA_EXPEDIENTES"]
TABLA_RESOLUCIONES = os.environ["TABLA_RESOLUCIONES"]
# Textract y Rekognition no existen en Estocolmo, donde vive el agente. Se llaman
# en Irlanda enviando los bytes del documento, que es lo que permite cruzar de región.
REGION_SERVICIOS_IA = os.environ.get("REGION_SERVICIOS_IA", "eu-west-1")

s3 = boto3.client("s3")
dynamodb = boto3.resource("dynamodb")
textract = boto3.client("textract", region_name=REGION_SERVICIOS_IA)
rekognition = boto3.client("rekognition", region_name=REGION_SERVICIOS_IA)


def _sin_decimal(valor):
    """DynamoDB devuelve Decimal, que json.dumps no sabe serializar."""
    if isinstance(valor, list):
        return [_sin_decimal(v) for v in valor]
    if isinstance(valor, dict):
        return {k: _sin_decimal(v) for k, v in valor.items()}
    if isinstance(valor, Decimal):
        return int(valor) if valor == valor.to_integral_value() else float(valor)
    return valor


def _leer_expediente(expediente):
    item = dynamodb.Table(TABLA_EXPEDIENTES).get_item(Key={"expediente": str(expediente)}).get("Item")
    return _sin_decimal(item) if item else None


def _leer_objeto(clave):
    try:
        return s3.get_object(Bucket=BUCKET, Key=clave)["Body"].read()
    except s3.exceptions.NoSuchKey:
        return None


def _con_cache(clave, calcular):
    """Guarda en S3 el resultado de leer un documento.

    Doce alumnos tramitan los mismos siete expedientes: sin esto se pagaría a
    Textract cien veces por leer la misma factura. Además garantiza que todos los
    agentes parten exactamente de la misma lectura, y las diferencias entre sus
    resoluciones se deben al agente y no al OCR.
    """
    guardado = _leer_objeto(clave)
    if guardado is not None:
        return json.loads(guardado)
    resultado = calcular()
    if "error" not in resultado:
        s3.put_object(Bucket=BUCKET, Key=clave, Body=json.dumps(resultado, ensure_ascii=False).encode("utf-8"),
                      ContentType="application/json")
    return resultado


# --------------------------------------------------------------------------
# Herramientas
# --------------------------------------------------------------------------

def consultar_expediente(args):
    expediente = _leer_expediente(args.get("expediente", ""))
    if not expediente:
        return {"error": f"No existe el expediente {args.get('expediente')!r}."}
    return expediente


def consultar_poliza(args):
    numero = str(args.get("numero_poliza", ""))
    item = dynamodb.Table(TABLA_POLIZAS).get_item(Key={"numero_poliza": numero}).get("Item")
    if not item:
        return {"error": f"No existe la póliza {numero!r}."}
    return _sin_decimal(item)


def leer_factura(args):
    expediente = str(args.get("expediente", ""))
    if not _leer_expediente(expediente):
        return {"error": f"No existe el expediente {expediente!r}."}

    def leer():
        imagen = _leer_objeto(f"expedientes/{expediente}/factura.png")
        if imagen is None:
            return {"error": f"El expediente {expediente} no tiene factura adjunta."}
        return logica.interpretar_factura(textract.analyze_expense(Document={"Bytes": imagen}))

    return _con_cache(f"lecturas/{expediente}/factura.json", leer)


def analizar_foto(args):
    expediente = str(args.get("expediente", ""))
    if not _leer_expediente(expediente):
        return {"error": f"No existe el expediente {expediente!r}."}

    def analizar():
        imagen = _leer_objeto(f"expedientes/{expediente}/foto.jpg")
        if imagen is None:
            return {"error": f"El expediente {expediente} no tiene ninguna foto adjunta."}
        etiquetas = rekognition.detect_labels(Image={"Bytes": imagen}, MaxLabels=15)["Labels"]
        textos = rekognition.detect_text(Image={"Bytes": imagen})["TextDetections"]
        return logica.resumir_foto(etiquetas, textos)

    return _con_cache(f"lecturas/{expediente}/foto.json", analizar)


def registrar_resolucion(args):
    expediente = str(args.get("expediente", ""))
    existe = _leer_expediente(expediente) is not None
    total_factura = None
    if existe:
        total_factura = leer_factura({"expediente": expediente}).get("total")

    errores = logica.validar_resolucion(args, existe, total_factura)
    if errores:
        # No se lanza excepción: el agente recibe los motivos y puede corregirse solo.
        return {"registrada": False, "errores": errores}

    ahora = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    tramitador = args["tramitador"]
    importe = Decimal(str(args["importe_a_pagar"]))
    # La marca de tiempo va en la clave para conservar todas las ejecuciones: comparar
    # dos resoluciones del mismo agente sobre el mismo expediente es parte de la práctica.
    clave_carta = f"resoluciones/{tramitador}/{expediente}_{ahora.replace(':', '')}.md"
    carta = (
        f"# Expediente {expediente}: {args['decision']}\n\n"
        f"- Tramitador: {tramitador}\n- Fecha: {ahora}\n- Importe a pagar: {importe:.2f} €\n\n"
        f"## Motivo\n\n{args['motivo'].strip()}\n\n## Carta al cliente\n\n{args['carta_cliente'].strip()}\n"
    )
    s3.put_object(Bucket=BUCKET, Key=clave_carta, Body=carta.encode("utf-8"), ContentType="text/markdown; charset=utf-8")
    dynamodb.Table(TABLA_RESOLUCIONES).put_item(Item={
        "expediente": expediente,
        "tramitador_fecha": f"{tramitador}#{ahora}",
        "tramitador": tramitador,
        "fecha": ahora,
        "decision": args["decision"],
        "importe_a_pagar": importe,
        "motivo": args["motivo"].strip(),
        "carta_s3": f"s3://{BUCKET}/{clave_carta}",
    })
    return {"registrada": True, "expediente": expediente, "decision": args["decision"],
            "importe_a_pagar": float(importe), "carta": f"s3://{BUCKET}/{clave_carta}"}


HERRAMIENTAS = {
    "consultar_expediente": consultar_expediente,
    "consultar_poliza": consultar_poliza,
    "leer_factura": leer_factura,
    "analizar_foto": analizar_foto,
    "registrar_resolucion": registrar_resolucion,
}


def manejador(event, context):
    """Punto de entrada. Averigua qué herramienta se pide y la ejecuta."""
    nombre = None
    personalizado = getattr(getattr(context, "client_context", None), "custom", None) or {}
    if "bedrockAgentCoreToolName" in personalizado:
        nombre = personalizado["bedrockAgentCoreToolName"].split("___")[-1]
    elif isinstance(event, dict) and "_herramienta" in event:
        # Atajo para probar una herramienta a mano con `aws lambda invoke`, sin Gateway.
        event = dict(event)
        nombre = event.pop("_herramienta")

    herramienta = HERRAMIENTAS.get(nombre)
    if herramienta is None:
        return {"error": f"Herramienta desconocida: {nombre!r}. Disponibles: {', '.join(HERRAMIENTAS)}."}
    print(json.dumps({"herramienta": nombre, "argumentos": {k: v for k, v in event.items() if k != "carta_cliente"}},
                     ensure_ascii=False, default=str))
    return herramienta(event or {})
