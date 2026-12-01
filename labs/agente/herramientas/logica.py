"""Lógica pura de las herramientas del agente: sin AWS, sin red, sin reloj.

Está separada de manejador.py para poder probarla en local con datos de verdad
(tests/) y porque es justo la parte que NO queremos dejar en manos del modelo:
interpretar importes, comprobar que una resolución es coherente. Todo lo que
se pueda decidir con un `if` se decide aquí y no en el prompt.
"""
import re
from decimal import Decimal, InvalidOperation

DECISIONES = ("ACEPTAR", "DENEGAR", "ESCALAR")
PATRON_TRAMITADOR = re.compile(r"^[a-z0-9][a-z0-9_-]{2,29}$")
PATRON_EXPEDIENTE = re.compile(r"^\d{4}-\d{4}$")

# Textract devuelve decenas de etiquetas de resumen; estas son las que usa el agente.
CAMPOS_FACTURA = {
    "VENDOR_NAME": "taller",
    "INVOICE_RECEIPT_ID": "numero_factura",
    "INVOICE_RECEIPT_DATE": "fecha_factura",
    "RECEIVER_NAME": "cliente",
    "SUBTOTAL": "base_imponible",
    "TAX": "iva",
    "TOTAL": "total",
}
CAMPOS_IMPORTE = {"base_imponible", "iva", "total"}


def importe_a_numero(texto):
    """'1.240,00 €' -> Decimal('1240.00'). Devuelve None si no es un importe.

    Las facturas españolas usan punto de millares y coma decimal, al revés de lo
    que espera `float()`. Si esto se deja al modelo, a veces lee 1.240 como 1,24.
    """
    if texto is None:
        return None
    limpio = re.sub(r"[^\d.,-]", "", str(texto))
    if not re.search(r"\d", limpio):
        return None
    if "," in limpio:
        limpio = limpio.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"-?\d{1,3}(\.\d{3})+", limpio):
        # Sin coma y con grupos de tres cifras: los puntos son millares ('1.240').
        limpio = limpio.replace(".", "")
    try:
        return Decimal(limpio)
    except InvalidOperation:
        return None


def fecha_a_iso(texto):
    """'24/11/2026' -> '2026-11-24'. Si no reconoce el formato, devuelve el texto tal cual."""
    m = re.fullmatch(r"\s*(\d{1,2})[/.-](\d{1,2})[/.-](\d{4})\s*", texto or "")
    if not m:
        return texto
    dia, mes, anio = (int(x) for x in m.groups())
    return f"{anio:04d}-{mes:02d}-{dia:02d}"


def _numero_json(valor):
    """Decimal -> float con dos decimales, que es lo que entiende JSON y el modelo."""
    return None if valor is None else float(round(valor, 2))


def interpretar_factura(respuesta):
    """Convierte la respuesta de Textract AnalyzeExpense en un resumen pequeño y tipado.

    La respuesta cruda son miles de líneas con geometría de cada palabra. Al agente
    solo le damos lo que necesita para decidir: cuanto menos contexto, menos tokens
    y menos ocasiones de liarse.
    """
    documentos = respuesta.get("ExpenseDocuments") or []
    if not documentos:
        return {"error": "Textract no ha encontrado ninguna factura en el documento."}
    doc = documentos[0]

    resumen, confianzas, otros = {}, [], {}
    for campo in doc.get("SummaryFields", []):
        tipo = campo.get("Type", {}).get("Text")
        valor = campo.get("ValueDetection", {})
        texto = (valor.get("Text") or "").strip()
        if tipo in CAMPOS_FACTURA and CAMPOS_FACTURA[tipo] not in resumen:
            nombre = CAMPOS_FACTURA[tipo]
            if nombre in CAMPOS_IMPORTE:
                resumen[nombre] = _numero_json(importe_a_numero(texto))
            elif nombre == "fecha_factura":
                resumen[nombre] = fecha_a_iso(texto)
            else:
                resumen[nombre] = texto
            confianzas.append(valor.get("Confidence", 0.0))
        elif tipo == "OTHER":
            # Campos que Textract ve pero no sabe clasificar: 'Matrícula:', 'CIF:'...
            etiqueta = (campo.get("LabelDetection", {}).get("Text") or "").strip(" :").lower()
            if etiqueta and "\n" not in texto:
                otros[etiqueta] = texto

    lineas = []
    for grupo in doc.get("LineItemGroups", []):
        for item in grupo.get("LineItems", []):
            campos = {c.get("Type", {}).get("Text"): c.get("ValueDetection", {}) for c in item.get("LineItemExpenseFields", [])}
            concepto = (campos.get("ITEM", {}).get("Text") or "").strip()
            importe = importe_a_numero(campos.get("PRICE", {}).get("Text"))
            if not concepto or importe is None:
                continue
            lineas.append({
                "concepto": concepto,
                "cantidad": _numero_json(importe_a_numero(campos.get("QUANTITY", {}).get("Text"))),
                "precio_unitario": _numero_json(importe_a_numero(campos.get("UNIT_PRICE", {}).get("Text"))),
                "importe_sin_iva": _numero_json(importe),
            })
            confianzas.append(campos.get("PRICE", {}).get("Confidence", 0.0))

    resultado = dict(resumen)
    if "matrícula" in otros:
        resultado["matricula"] = otros["matrícula"]
    if "vehículo" in otros:
        resultado["vehiculo"] = otros["vehículo"]
    resultado["lineas"] = lineas
    resultado["confianza_minima"] = round(min(confianzas), 1) if confianzas else 0.0

    # Comprobación cruzada que no cuesta nada y detecta una lectura mala: si las
    # líneas no suman la base, el agente debe saberlo en vez de fiarse del total.
    suma = sum((Decimal(str(l["importe_sin_iva"])) for l in lineas), Decimal("0"))
    base = resumen.get("base_imponible")
    resultado["las_lineas_suman_la_base"] = base is not None and abs(suma - Decimal(str(base))) <= Decimal("0.01")
    return resultado


def resumir_foto(etiquetas, textos, confianza_minima=80.0):
    """Reduce las respuestas de Rekognition (DetectLabels y DetectText) a lo útil.

    Rekognition no sabe decir «este coche está abollado»: describe lo que hay en la
    imagen. Sirve para comprobar que la foto es de un vehículo y qué texto se lee en
    él (modelo, matrícula), no para peritar el daño.
    """
    nombres = [e["Name"] for e in etiquetas if e.get("Confidence", 0) >= confianza_minima]
    lineas = [t["DetectedText"] for t in textos if t.get("Type") == "LINE" and t.get("Confidence", 0) >= confianza_minima]
    return {
        "es_un_vehiculo": any(n in ("Car", "Vehicle", "Transportation") for n in nombres),
        "etiquetas": nombres,
        "texto_legible_en_la_foto": lineas,
        "aviso": "Rekognition describe la imagen; no valora daños ni identifica el vehículo con certeza.",
    }


def validar_resolucion(datos, expediente_existe, total_factura=None):
    """Devuelve la lista de motivos por los que una resolución NO se puede registrar.

    Lista vacía significa que es válida. Estas reglas son la red de seguridad: da
    igual lo que el modelo haya razonado, una resolución incoherente no entra en la
    base de datos. `total_factura` es el total leído por Textract, o None si el
    expediente no tiene factura legible.
    """
    errores = []

    expediente = str(datos.get("expediente") or "")
    if not PATRON_EXPEDIENTE.fullmatch(expediente):
        errores.append("'expediente' debe tener el formato AAAA-NNNN, por ejemplo 2026-0042.")
    elif not expediente_existe:
        errores.append(f"El expediente {expediente} no existe.")

    tramitador = str(datos.get("tramitador") or "")
    if not PATRON_TRAMITADOR.fullmatch(tramitador):
        errores.append("'tramitador' debe ser tu identificador en minúsculas, por ejemplo alumno5.")

    decision = datos.get("decision")
    if decision not in DECISIONES:
        errores.append(f"'decision' debe ser una de: {', '.join(DECISIONES)}.")

    importe = datos.get("importe_a_pagar")
    # bool es subclase de int en Python: sin esta comprobación, True pasaría por 1 euro.
    if isinstance(importe, bool) or not isinstance(importe, (int, float, Decimal)):
        errores.append("'importe_a_pagar' debe ser un número en euros, con punto decimal.")
    else:
        importe = Decimal(str(importe))
        if importe < 0:
            errores.append("'importe_a_pagar' no puede ser negativo.")
        elif importe != round(importe, 2):
            errores.append("'importe_a_pagar' no puede tener más de dos decimales.")
        elif decision == "ACEPTAR" and importe == 0:
            errores.append("Una resolución ACEPTAR debe pagar algo. Si no hay nada que pagar, la decisión es DENEGAR.")
        elif decision in ("DENEGAR", "ESCALAR") and importe != 0:
            errores.append(f"Una resolución {decision} no paga nada: 'importe_a_pagar' debe ser 0.")
        elif decision == "ACEPTAR" and total_factura is None:
            errores.append("No se puede ACEPTAR un expediente sin una factura legible. Lee la factura o ESCALA.")
        elif decision == "ACEPTAR" and importe > Decimal(str(total_factura)):
            errores.append(f"'importe_a_pagar' ({importe} €) supera el total de la factura ({total_factura} €).")

    if len(str(datos.get("motivo") or "").strip()) < 20:
        errores.append("'motivo' debe explicar la decisión (mínimo 20 caracteres).")
    if len(str(datos.get("carta_cliente") or "").strip()) < 80:
        errores.append("'carta_cliente' debe ser la carta completa al cliente (mínimo 80 caracteres).")
    return errores
