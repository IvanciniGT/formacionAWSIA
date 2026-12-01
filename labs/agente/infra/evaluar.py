"""Compara las resoluciones registradas con las soluciones y saca una clasificación por tramitador.

    python3 infra/evaluar.py                 # todos los tramitadores
    python3 infra/evaluar.py alumno5         # el detalle de uno

Lee la tabla de resoluciones de DynamoDB: no llama a ningún modelo. Para cada
expediente se evalúa la ÚLTIMA resolución de cada tramitador. Una resolución es
correcta si coinciden la decisión y el importe (al céntimo).

Esto es una evaluación de agentes en miniatura: un conjunto de casos con respuesta
conocida y una comprobación automática. Sin algo así, «el agente funciona» solo
significa «la última vez que miré, acertó».
"""
import json
import sys
from collections import defaultdict
from decimal import Decimal

import comun as c


def leer_resoluciones(s):
    tabla = s.resource("dynamodb").Table(c.TABLA_RESOLUCIONES)
    filas, respuesta = [], tabla.scan()
    filas.extend(respuesta["Items"])
    while "LastEvaluatedKey" in respuesta:
        respuesta = tabla.scan(ExclusiveStartKey=respuesta["LastEvaluatedKey"])
        filas.extend(respuesta["Items"])
    return filas


def evaluar(filas, soluciones):
    """Devuelve {tramitador: {expediente: (correcta, resolución, nº de intentos)}}."""
    por_tramitador = defaultdict(lambda: defaultdict(list))
    for fila in filas:
        por_tramitador[fila["tramitador"]][fila["expediente"]].append(fila)
    resultado = {}
    for tramitador, expedientes in por_tramitador.items():
        resultado[tramitador] = {}
        for expediente, intentos in expedientes.items():
            if expediente not in soluciones:
                continue
            ultima = max(intentos, key=lambda f: f["fecha"])
            esperado = soluciones[expediente]
            correcta = (ultima["decision"] == esperado["decision"]
                        and Decimal(str(ultima["importe_a_pagar"])) == Decimal(str(esperado["importe_a_pagar"])))
            resultado[tramitador][expediente] = (correcta, ultima, len(intentos))
    return resultado


def main():
    soluciones = {x["expediente"]: x for x in json.loads((c.LAB / "datos" / "soluciones.json").read_text(encoding="utf-8"))}
    s, _ = c.sesion()
    resultado = evaluar(leer_resoluciones(s), soluciones)
    if not resultado:
        raise SystemExit("Todavía no hay ninguna resolución registrada.")

    solo = sys.argv[1] if len(sys.argv) > 1 else None
    expedientes = sorted(soluciones)
    print(f"\n{'tramitador':<16}" + "".join(f"{e[-4:]:>6}" for e in expedientes) + "   aciertos")
    for tramitador in sorted(resultado, key=lambda t: -sum(r[0] for r in resultado[t].values())):
        celdas = ""
        for e in expedientes:
            r = resultado[tramitador].get(e)
            celdas += f"{'·' if r is None else ('✓' if r[0] else '✗'):>6}"
        aciertos = sum(r[0] for r in resultado[tramitador].values())
        print(f"{tramitador:<16}{celdas}   {aciertos}/{len(expedientes)}")
    print("  ✓ correcta   ✗ incorrecta   · sin tramitar")

    if solo:
        if solo not in resultado:
            raise SystemExit(f"\nEl tramitador {solo!r} no ha registrado ninguna resolución.")
        print(f"\nDetalle de {solo}:")
        for e in expedientes:
            r = resultado[solo].get(e)
            esperado = soluciones[e]
            if r is None:
                print(f"\n{e}  sin tramitar")
                continue
            correcta, ultima, intentos = r
            print(f"\n{e}  {'✓' if correcta else '✗'}  registrado: {ultima['decision']} {Decimal(str(ultima['importe_a_pagar'])):.2f} €"
                  f"  ·  esperado: {esperado['decision']} {esperado['importe_a_pagar']:.2f} €  ·  {intentos} intento(s)")
            print(f"   motivo del agente: {ultima['motivo'][:300]}")
            if not correcta:
                print(f"   solución: {esperado['por_que']}")
                print(f"   carta: {ultima['carta_s3']}")


if __name__ == "__main__":
    main()
