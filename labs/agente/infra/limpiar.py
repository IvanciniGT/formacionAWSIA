"""Borra de AWS todo lo que creó desplegar.py. Lo lanza el formador al acabar el curso.

    python3 infra/limpiar.py            # enseña lo que borraría, sin borrar nada
    python3 infra/limpiar.py --borrar   # borra de verdad

No toca los agentes que hayan creado los alumnos (`agente_siniestros_alumnoN`):
los lista para que cada uno borre el suyo, o se borran con --tambien-alumnos.
"""
import argparse

from botocore.exceptions import ClientError

import comun as c

NO_EXISTE = ("ResourceNotFoundException", "NoSuchEntity", "NoSuchBucket", "ResourceNotFound")


def intentar(descripcion, accion, borrar):
    if not borrar:
        print(f"  [se borraría] {descripcion}")
        return
    try:
        accion()
        print(f"  borrado: {descripcion}")
    except ClientError as e:
        if e.response["Error"]["Code"] in NO_EXISTE:
            print(f"  no existía: {descripcion}")
        else:
            print(f"  ERROR al borrar {descripcion}: {e}")


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--borrar", action="store_true", help="borra de verdad; sin esto solo lista")
    p.add_argument("--tambien-alumnos", action="store_true", help="borra también los agentes agente_siniestros_* de los alumnos")
    args = p.parse_args()

    s, cuenta = c.sesion()
    ac, iam = s.client("bedrock-agentcore-control"), s.client("iam")

    print("Agentes (harness)")
    for h in ac.list_harnesses(maxResults=100).get("harnesses", []):
        nombre = h["harnessName"]
        if nombre == c.HARNESS_FORMADOR or (args.tambien_alumnos and nombre.startswith("agente_siniestros_")):
            intentar(f"agente {nombre}", lambda h=h: ac.delete_harness(harnessId=h["harnessId"], deleteManagedMemory=True), args.borrar)
        elif nombre.startswith("agente_siniestros_"):
            print(f"  [de un alumno, no se toca] {nombre}")

    print("Gateway")
    for g in ac.list_gateways(maxResults=100).get("items", []):
        if g["name"] != c.GATEWAY:
            continue
        for t in ac.list_gateway_targets(gatewayIdentifier=g["gatewayId"], maxResults=100).get("items", []):
            intentar(f"destino {t['name']}", lambda t=t: ac.delete_gateway_target(gatewayIdentifier=g["gatewayId"], targetId=t["targetId"]), args.borrar)
        if args.borrar:
            # La gateway no se puede borrar mientras le queden destinos, y el borrado es asíncrono.
            import time
            for _ in range(30):
                if not ac.list_gateway_targets(gatewayIdentifier=g["gatewayId"]).get("items"):
                    break
                time.sleep(3)
        intentar(f"gateway {g['name']}", lambda: ac.delete_gateway(gatewayIdentifier=g["gatewayId"]), args.borrar)

    print("Lambda")
    intentar(f"función {c.FUNCION}", lambda: s.client("lambda").delete_function(FunctionName=c.FUNCION), args.borrar)
    intentar(f"registros /aws/lambda/{c.FUNCION}", lambda: s.client("logs").delete_log_group(logGroupName=f"/aws/lambda/{c.FUNCION}"), args.borrar)

    print("Datos")
    ddb = s.client("dynamodb")
    for tabla in (c.TABLA_POLIZAS, c.TABLA_EXPEDIENTES, c.TABLA_RESOLUCIONES):
        intentar(f"tabla {tabla}", lambda tabla=tabla: ddb.delete_table(TableName=tabla), args.borrar)
    bucket = c.nombre_bucket(cuenta)

    def vaciar_y_borrar():
        b = s.resource("s3").Bucket(bucket)
        b.objects.all().delete()
        b.delete()
    intentar(f"bucket {bucket} y todo su contenido (incluidas las cartas)", vaciar_y_borrar, args.borrar)

    print("Permisos")
    for g in iam.get_paginator("list_groups").paginate():
        for grupo in g["Groups"]:
            if c.POLITICA_ALUMNOS in iam.list_group_policies(GroupName=grupo["GroupName"])["PolicyNames"]:
                intentar(f"política {c.POLITICA_ALUMNOS} del grupo {grupo['GroupName']}",
                         lambda grupo=grupo: iam.delete_group_policy(GroupName=grupo["GroupName"], PolicyName=c.POLITICA_ALUMNOS), args.borrar)
    for rol in (c.ROL_HARNESS, c.ROL_GATEWAY, c.ROL_LAMBDA):
        def borrar_rol(rol=rol):
            for politica in iam.list_role_policies(RoleName=rol)["PolicyNames"]:
                iam.delete_role_policy(RoleName=rol, PolicyName=politica)
            iam.delete_role(RoleName=rol)
        intentar(f"rol {rol}", borrar_rol, args.borrar)

    if args.borrar and c.FICHERO_DESPLIEGUE.exists():
        c.FICHERO_DESPLIEGUE.unlink()
    if not args.borrar:
        print("\nNo se ha borrado nada. Repite con --borrar para borrar.")


if __name__ == "__main__":
    main()
