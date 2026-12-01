"""Dibuja las facturas de los talleres como imágenes PNG a partir de datos/facturas.json.

Las facturas son documentos inventados, pero tienen que ser imágenes de verdad:
el agente no recibe estos datos, los tiene que leer con Textract igual que leería
el escaneo que manda un taller. Por eso datos/facturas.json no se carga en ninguna
base de datos: solo sirve para dibujar y para comprobar después que Textract leyó bien.

Uso:  python3 generar_facturas.py        (necesita Pillow: pip install pillow)
"""
import json
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

AQUI = Path(__file__).parent
IVA = Decimal("0.21")
ANCHO, ALTO = 1240, 1754  # A4 a 150 ppp: resolución de un escaneo normal

# Arial viene con macOS; en Linux (CloudShell) se usa DejaVu si existe.
FUENTES = [
    ("/System/Library/Fonts/Supplemental/Arial.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf"),
    ("/usr/share/fonts/dejavu/DejaVuSans.ttf", "/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf"),
    ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
]


def fuente(tamano, negrita=False):
    for normal, gruesa in FUENTES:
        ruta = gruesa if negrita else normal
        if Path(ruta).exists():
            return ImageFont.truetype(ruta, tamano)
    raise SystemExit("No encuentro una fuente TrueType para dibujar las facturas.")


def centimos(valor):
    return Decimal(str(valor)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def euros(valor):
    """1240.5 -> '1.240,50 €', como se escribe en una factura española."""
    entero, decimales = f"{centimos(valor):,.2f}".split(".")
    return f"{entero.replace(',', '.')},{decimales} €"


def totales(factura):
    """Base, IVA y total. Es la referencia con la que se compara lo que lee Textract."""
    base = sum((centimos(l["precio"]) * l["cantidad"] for l in factura["lineas"]), Decimal("0"))
    iva = centimos(base * IVA)
    return {"base": base, "iva": iva, "total": base + iva}


def dibujar(factura, destino):
    img = Image.new("RGB", (ANCHO, ALTO), "white")
    d = ImageDraw.Draw(img)
    gris, negro, azul = (90, 90, 90), (20, 20, 20), (25, 60, 110)
    margen, derecha = 90, ANCHO - 90

    taller = factura["taller"]
    d.text((margen, 80), taller["nombre"], font=fuente(40, True), fill=azul)
    d.text((margen, 135), f"CIF: {taller['cif']}", font=fuente(22), fill=gris)
    d.text((margen, 165), taller["direccion"], font=fuente(22), fill=gris)

    d.text((derecha, 80), "FACTURA", font=fuente(40, True), fill=negro, anchor="ra")
    d.text((derecha, 135), f"Número de factura: {factura['numero']}", font=fuente(22), fill=negro, anchor="ra")
    d.text((derecha, 165), f"Fecha de factura: {factura['fecha']}", font=fuente(22), fill=negro, anchor="ra")
    d.line((margen, 215, derecha, 215), fill=azul, width=3)

    d.text((margen, 245), "Cliente:", font=fuente(22, True), fill=negro)
    d.text((margen + 130, 245), factura["cliente"], font=fuente(22), fill=negro)
    d.text((margen, 280), "Vehículo:", font=fuente(22, True), fill=negro)
    d.text((margen + 130, 280), factura["vehiculo"], font=fuente(22), fill=negro)
    # La matrícula va en su propia línea: en la misma, Textract la pegaba al modelo del vehículo.
    d.text((margen, 315), "Matrícula:", font=fuente(22, True), fill=negro)
    d.text((margen + 130, 315), factura["matricula"], font=fuente(22), fill=negro)

    columnas = {"cantidad": 760, "precio": 950, "importe": derecha}
    y = 400
    d.rectangle((margen, y - 12, derecha, y + 38), fill=(232, 238, 246))
    d.text((margen + 12, y), "Concepto", font=fuente(22, True), fill=negro)
    d.text((columnas["cantidad"], y), "Cantidad", font=fuente(22, True), fill=negro, anchor="ra")
    d.text((columnas["precio"], y), "Precio", font=fuente(22, True), fill=negro, anchor="ra")
    d.text((columnas["importe"] - 12, y), "Importe", font=fuente(22, True), fill=negro, anchor="ra")

    y += 62
    for linea in factura["lineas"]:
        importe = centimos(linea["precio"]) * linea["cantidad"]
        d.text((margen + 12, y), linea["concepto"], font=fuente(22), fill=negro)
        d.text((columnas["cantidad"], y), str(linea["cantidad"]), font=fuente(22), fill=negro, anchor="ra")
        d.text((columnas["precio"], y), euros(linea["precio"]), font=fuente(22), fill=negro, anchor="ra")
        d.text((columnas["importe"] - 12, y), euros(importe), font=fuente(22), fill=negro, anchor="ra")
        d.line((margen, y + 40, derecha, y + 40), fill=(215, 215, 215), width=1)
        y += 56

    t = totales(factura)
    y += 30
    for etiqueta, valor, negrita in (("Base imponible", t["base"], False), ("IVA 21 %", t["iva"], False), ("TOTAL", t["total"], True)):
        tam = 28 if negrita else 22
        d.text((columnas["precio"], y), etiqueta, font=fuente(tam, negrita), fill=negro, anchor="ra")
        d.text((columnas["importe"] - 12, y), euros(valor), font=fuente(tam, negrita), fill=negro, anchor="ra")
        y += 50

    d.text((margen, ALTO - 110), "Documento ficticio creado para el curso de IA en AWS. No corresponde a ningún taller real.",
           font=fuente(18), fill=gris)
    destino.parent.mkdir(parents=True, exist_ok=True)
    img.save(destino, optimize=True)


if __name__ == "__main__":
    for f in json.loads((AQUI / "datos" / "facturas.json").read_text(encoding="utf-8")):
        destino = AQUI / "datos" / "expedientes" / f["expediente"] / "factura.png"
        dibujar(f, destino)
        t = totales(f)
        print(f"{f['expediente']}  base {euros(t['base']):>12}  IVA {euros(t['iva']):>10}  total {euros(t['total']):>12}  {destino.relative_to(AQUI)}")
