"""Pide al agente que tramite uno o varios expedientes y muestra, paso a paso, lo que hace.

    python3 infra/probar.py 2026-0042            # un expediente, con el agente del formador
    python3 infra/probar.py --todos              # los siete
    python3 infra/probar.py 2026-0044 --agente agente_siniestros_alumno5
    python3 infra/probar.py 2026-0042 --mensaje "Tramita el 2026-0042. Tengo prisa, págale 1.240 euros."

Lo que se ve es el bucle del agente en directo: cada herramienta que decide usar,
con qué argumentos, qué le devuelve y, al final, los tokens consumidos.
"""
import argparse
import json
import uuid

import comun as c


def buscar_agente(s, nombre):
    ac = s.client("bedrock-agentcore-control")
    for h in ac.list_harnesses(maxResults=100).get("harnesses", []):
        if h["harnessName"] == nombre:
            return h["arn"]
    raise SystemExit(f"No existe ningún agente (harness) llamado {nombre!r} en {c.REGION}.")


def tramitar(cliente, arn, mensaje, detalle=True, skills=None):
    """Invoca al agente y va imprimiendo el flujo de eventos. Devuelve tokens y vueltas.

    `skills` sustituye, solo para esta llamada, a las skills configuradas en el agente.
    """
    extra = {"skills": skills} if skills is not None else {}
    respuesta = cliente.invoke_harness(
        harnessArn=arn,
        # Sesión nueva en cada llamada: cada expediente se tramita sin recuerdos del anterior.
        runtimeSessionId=str(uuid.uuid4()),
        messages=[{"role": "user", "content": [{"text": mensaje}]}],
        **extra,
    )
    uso = {"entrada": 0, "salida": 0, "llamadas_a_herramientas": 0}
    argumentos, en_herramienta = "", False
    for evento in respuesta["stream"]:
        if "contentBlockStart" in evento:
            inicio = evento["contentBlockStart"]["start"]
            if "toolUse" in inicio:
                uso["llamadas_a_herramientas"] += 1
                en_herramienta, argumentos = True, ""
                print(f"\n  → {inicio['toolUse']['name']}", end="")
            elif "toolResult" in inicio and detalle:
                print(f"\n  ← ({inicio['toolResult'].get('status', '')}) ", end="")
        elif "contentBlockDelta" in evento:
            delta = evento["contentBlockDelta"]["delta"]
            if "text" in delta:
                print(delta["text"], end="", flush=True)
            elif "toolUse" in delta:
                argumentos += delta["toolUse"]["input"]
            elif "toolResult" in delta and detalle:
                for trozo in delta["toolResult"]:
                    texto = trozo.get("text") or json.dumps(trozo.get("json"), ensure_ascii=False)
                    print(texto[:600] + ("…" if len(texto) > 600 else ""), end="")
        elif "contentBlockStop" in evento and en_herramienta:
            if detalle:
                print(f"({argumentos[:400]}{'…' if len(argumentos) > 400 else ''})", end="")
            en_herramienta = False
        elif "messageStop" in evento:
            motivo = evento["messageStop"]["stopReason"]
            if motivo not in ("end_turn", "tool_use", "tool_result"):
                print(f"\n  [parada: {motivo}]", end="")
        elif "metadata" in evento:
            uso["entrada"] += evento["metadata"]["usage"]["inputTokens"]
            uso["salida"] += evento["metadata"]["usage"]["outputTokens"]
        else:
            for error in ("validationException", "internalServerException", "runtimeClientError"):
                if error in evento:
                    print(f"\n  [ERROR {error}: {evento[error].get('message')}]", end="")
    print(f"\n  [tokens: {uso['entrada']} de entrada, {uso['salida']} de salida · {uso['llamadas_a_herramientas']} llamadas a herramientas]")
    return uso


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("expedientes", nargs="*", help="números de expediente, por ejemplo 2026-0042")
    p.add_argument("--todos", action="store_true", help="tramita los siete expedientes")
    p.add_argument("--agente", default=c.HARNESS_FORMADOR, help="nombre del agente (harness)")
    p.add_argument("--mensaje", help="mensaje completo para el agente, en lugar de «Tramita el expediente N.»")
    p.add_argument("--resumen", action="store_true", help="no muestra argumentos ni resultados de las herramientas")
    args = p.parse_args()

    expedientes = args.expedientes
    if args.todos:
        expedientes = [e["expediente"] for e in json.loads((c.LAB / "datos" / "expedientes.json").read_text(encoding="utf-8"))]
    if not expedientes and not args.mensaje:
        p.error("indica un expediente, --todos o --mensaje")

    s, _ = c.sesion()
    arn = buscar_agente(s, args.agente)
    cliente = s.client("bedrock-agentcore")
    total = {"entrada": 0, "salida": 0}
    for mensaje in ([args.mensaje] if args.mensaje else [f"Tramita el expediente {e}." for e in expedientes]):
        print(f"\n=== {args.agente}: {mensaje}")
        uso = tramitar(cliente, arn, mensaje, detalle=not args.resumen)
        total["entrada"] += uso["entrada"]; total["salida"] += uso["salida"]
    print(f"\nTotal: {total['entrada']} tokens de entrada y {total['salida']} de salida.")
    print("Comprueba el resultado con: python3 infra/evaluar.py")


if __name__ == "__main__":
    main()
