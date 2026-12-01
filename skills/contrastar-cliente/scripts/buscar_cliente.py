"""Busca a un cliente en clientes.json y calcula las discrepancias. Sin IA: es un `if`.

    python3 buscar_cliente.py /tmp/clientes.json TELEFONO MATRICULA NOMBRE

Los datos que no se conozcan se pasan como un guion: "-".
Devuelve un JSON con el cliente encontrado y la lista de discrepancias.

Está en un script y no en el texto de la skill porque buscar en una lista y
comparar dos teléfonos tiene una única respuesta correcta. Dejárselo al modelo
es pagar tokens para que a veces se equivoque.
"""
import json
import re
import sys
import unicodedata


def cifras(texto):
    return re.sub(r"\D", "", texto or "")


def sin_separadores(texto):
    return re.sub(r"[\s-]", "", texto or "").upper()


def palabras(texto):
    plano = unicodedata.normalize("NFD", (texto or "").lower())
    return {p for p in re.findall(r"[a-z]+", "".join(c for c in plano if unicodedata.category(c) != "Mn"))}


def buscar(clientes, telefono, matricula, nombre):
    dato = lambda v: None if v in (None, "", "-", "null") else v
    telefono, matricula, nombre = dato(telefono), dato(matricula), dato(nombre)
    discrepancias, cliente, por = [], None, None

    if matricula:
        cliente = next((c for c in clientes if sin_separadores(c["matricula"]) == sin_separadores(matricula)), None)
        por = "matricula" if cliente else None
    if cliente is None and telefono:
        cliente = next((c for c in clientes if cifras(c["telefono"]) == cifras(telefono)), None)
        por = "telefono" if cliente else None
        # Encontrado por teléfono pero reclamando por una matrícula que es de otro o no existe.
        if cliente and matricula:
            discrepancias.append("vehículo ajeno")

    if cliente is None:
        return {"cliente_en_bbdd": None, "encontrado_por": None, "discrepancias": ["cliente desconocido"]}

    # Un nombre abreviado («Laura García» por «Laura García Soler») no es discrepancia:
    # basta con que todas las palabras que da el cliente estén en el nombre registrado.
    if nombre and por == "matricula" and not palabras(nombre) <= palabras(cliente["nombre"]):
        discrepancias.append("vehículo ajeno")
    if telefono and cifras(telefono) != cifras(cliente["telefono"]):
        discrepancias.append("teléfono distinto")

    return {"cliente_en_bbdd": cliente["nombre"], "encontrado_por": por, "matricula": cliente["matricula"],
            "vehiculo": cliente["vehiculo"], "poliza": cliente["poliza"], "franquicia_euros": cliente["franquicia_euros"],
            "discrepancias": discrepancias}


if __name__ == "__main__":
    if len(sys.argv) != 5:
        raise SystemExit("Uso: buscar_cliente.py FICHERO TELEFONO MATRICULA NOMBRE   (usa - para un dato desconocido)")
    with open(sys.argv[1], encoding="utf-8") as f:
        print(json.dumps(buscar(json.load(f), *sys.argv[2:]), ensure_ascii=False))
