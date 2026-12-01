"""Despliega en AWS todo lo que necesita el agente de siniestros. Lo lanza el formador, una vez.

    python3 infra/desplegar.py                      # infraestructura + agente del formador
    python3 infra/desplegar.py --permisos-alumnos   # además, da permisos a los alumnos
    python3 infra/desplegar.py --agentes-alumnos 12 # además, deja creado el agente de cada alumno

Se puede repetir sin miedo: lo que ya existe se reutiliza, y el código de la Lambda,
el esquema de las herramientas y la configuración del agente se actualizan.

Qué crea (todo con el prefijo `agente-siniestros`), en este orden:
  1. Bucket S3 con las facturas y fotos de los expedientes.
  2. Tres tablas DynamoDB: pólizas, expedientes y resoluciones.
  3. Función Lambda con las cinco herramientas.
  4. Gateway de AgentCore que expone la Lambda como herramientas MCP.
  5. Rol de ejecución compartido para los agentes (el del formador y los de los alumnos).
  6. Agente (harness) del formador.
  7. Opcional: permisos para que los alumnos creen su propio agente.
"""
import argparse
import io
import json
import time
import zipfile
from decimal import Decimal

from botocore.exceptions import ClientError

import comun as c


def crear_rol(iam, nombre, servicio, politica, cuenta, descripcion):
    """Crea (o actualiza) un rol que solo puede asumir `servicio` desde esta cuenta."""
    confianza = {
        "Version": "2012-10-17",
        "Statement": [{
            "Effect": "Allow",
            "Principal": {"Service": servicio},
            "Action": "sts:AssumeRole",
            # Sin esta condición, el mismo servicio actuando para OTRA cuenta podría
            # asumir el rol (problema del «suplente confundido»).
            "Condition": {"StringEquals": {"aws:SourceAccount": cuenta}},
        }],
    }
    try:
        arn = iam.create_role(RoleName=nombre, AssumeRolePolicyDocument=json.dumps(confianza), Description=descripcion)["Role"]["Arn"]
        creado = True
    except ClientError as e:
        if e.response["Error"]["Code"] != "EntityAlreadyExists":
            raise
        arn = iam.get_role(RoleName=nombre)["Role"]["Arn"]
        creado = False
    iam.put_role_policy(RoleName=nombre, PolicyName="permisos", PolicyDocument=json.dumps(politica))
    print(f"  rol {nombre}: {'creado' if creado else 'ya existía, política actualizada'}")
    return arn, creado


def desplegar_datos(s, cuenta):
    bucket = c.nombre_bucket(cuenta)
    s3 = s.client("s3")
    try:
        s3.create_bucket(Bucket=bucket, CreateBucketConfiguration={"LocationConstraint": c.REGION})
        print(f"  bucket {bucket}: creado")
    except ClientError as e:
        if e.response["Error"]["Code"] != "BucketAlreadyOwnedByYou":
            raise
        print(f"  bucket {bucket}: ya existía")
    for fichero in sorted((c.LAB / "datos" / "expedientes").glob("*/*")):
        clave = f"expedientes/{fichero.parent.name}/{fichero.name}"
        s3.upload_file(str(fichero), bucket, clave)
    # Las lecturas de Textract y Rekognition se guardan en S3 para no repetirlas. Si
    # se redespliega con facturas nuevas, las lecturas antiguas ya no valen.
    viejas = s3.list_objects_v2(Bucket=bucket, Prefix="lecturas/").get("Contents", [])
    if viejas:
        s3.delete_objects(Bucket=bucket, Delete={"Objects": [{"Key": o["Key"]} for o in viejas]})
    print("  documentos de los expedientes subidos")

    ddb = s.client("dynamodb")
    tablas = {
        c.TABLA_POLIZAS: [("numero_poliza", "HASH")],
        c.TABLA_EXPEDIENTES: [("expediente", "HASH")],
        c.TABLA_RESOLUCIONES: [("expediente", "HASH"), ("tramitador_fecha", "RANGE")],
    }
    for nombre, claves in tablas.items():
        try:
            ddb.create_table(
                TableName=nombre,
                KeySchema=[{"AttributeName": a, "KeyType": t} for a, t in claves],
                AttributeDefinitions=[{"AttributeName": a, "AttributeType": "S"} for a, _ in claves],
                BillingMode="PAY_PER_REQUEST",  # sin capacidad reservada: si nadie la usa, no cuesta
            )
            print(f"  tabla {nombre}: creada")
        except ClientError as e:
            if e.response["Error"]["Code"] != "ResourceInUseException":
                raise
            print(f"  tabla {nombre}: ya existía")
    for nombre in tablas:
        ddb.get_waiter("table_exists").wait(TableName=nombre)

    recurso = s.resource("dynamodb")
    for tabla, fichero in ((c.TABLA_POLIZAS, "polizas.json"), (c.TABLA_EXPEDIENTES, "expedientes.json")):
        # DynamoDB no admite float: los números se cargan como Decimal.
        filas = json.loads((c.LAB / "datos" / fichero).read_text(encoding="utf-8"), parse_float=Decimal)
        with recurso.Table(tabla).batch_writer() as lote:
            for fila in filas:
                lote.put_item(Item=fila)
        print(f"  {tabla}: {len(filas)} filas sembradas")
    return bucket


def desplegar_lambda(s, cuenta, bucket):
    iam, lam = s.client("iam"), s.client("lambda")
    tablas = [f"arn:aws:dynamodb:{c.REGION}:{cuenta}:table/{t}" for t in (c.TABLA_POLIZAS, c.TABLA_EXPEDIENTES, c.TABLA_RESOLUCIONES)]
    politica = {
        "Version": "2012-10-17",
        "Statement": [
            {"Sid": "Registros", "Effect": "Allow",
             "Action": ["logs:CreateLogGroup", "logs:CreateLogStream", "logs:PutLogEvents"],
             "Resource": f"arn:aws:logs:{c.REGION}:{cuenta}:log-group:/aws/lambda/{c.FUNCION}*"},
            {"Sid": "LeerDatos", "Effect": "Allow", "Action": ["dynamodb:GetItem"], "Resource": tablas[:2]},
            # Sobre las resoluciones solo puede AÑADIR: ni leer, ni modificar, ni borrar.
            {"Sid": "EscribirResoluciones", "Effect": "Allow", "Action": ["dynamodb:PutItem"], "Resource": tablas[2]},
            {"Sid": "LeerDocumentos", "Effect": "Allow", "Action": ["s3:GetObject"],
             "Resource": [f"arn:aws:s3:::{bucket}/expedientes/*", f"arn:aws:s3:::{bucket}/lecturas/*"]},
            {"Sid": "EscribirLecturasYCartas", "Effect": "Allow", "Action": ["s3:PutObject"],
             "Resource": [f"arn:aws:s3:::{bucket}/lecturas/*", f"arn:aws:s3:::{bucket}/resoluciones/*"]},
            # s3:GetObject sobre una clave inexistente da 403 en vez de 404 si falta ListBucket,
            # y la Lambda necesita distinguir «no hay foto» de «no tengo permiso».
            {"Sid": "ListarBucket", "Effect": "Allow", "Action": ["s3:ListBucket"], "Resource": f"arn:aws:s3:::{bucket}"},
            {"Sid": "ServiciosDeIA", "Effect": "Allow",
             "Action": ["textract:AnalyzeExpense", "rekognition:DetectLabels", "rekognition:DetectText"], "Resource": "*"},
        ],
    }
    rol, _ = crear_rol(iam, c.ROL_LAMBDA, "lambda.amazonaws.com", politica, cuenta, "Herramientas del agente de siniestros")

    paquete = io.BytesIO()
    with zipfile.ZipFile(paquete, "w", zipfile.ZIP_DEFLATED) as z:
        for fichero in sorted((c.LAB / "herramientas").glob("*.py")):
            z.write(fichero, fichero.name)
    entorno = {"Variables": {
        "BUCKET": bucket, "TABLA_POLIZAS": c.TABLA_POLIZAS, "TABLA_EXPEDIENTES": c.TABLA_EXPEDIENTES,
        "TABLA_RESOLUCIONES": c.TABLA_RESOLUCIONES, "REGION_SERVICIOS_IA": c.REGION_SERVICIOS_IA,
    }}
    # Un rol recién creado tarda unos segundos en ser visible para Lambda: se reintenta.
    for intento in range(12):
        try:
            arn = lam.create_function(
                FunctionName=c.FUNCION, Runtime="python3.13", Handler="manejador.manejador", Role=rol,
                Code={"ZipFile": paquete.getvalue()}, Timeout=30, MemorySize=256, Environment=entorno,
                Description="Herramientas del agente de siniestros (curso de IA en AWS)",
            )["FunctionArn"]
            print(f"  función {c.FUNCION}: creada")
            break
        except ClientError as e:
            codigo = e.response["Error"]["Code"]
            if codigo == "ResourceConflictException":
                lam.update_function_code(FunctionName=c.FUNCION, ZipFile=paquete.getvalue())
                lam.get_waiter("function_updated_v2").wait(FunctionName=c.FUNCION)
                arn = lam.update_function_configuration(FunctionName=c.FUNCION, Environment=entorno, Timeout=30, MemorySize=256)["FunctionArn"]
                print(f"  función {c.FUNCION}: código actualizado")
                break
            if codigo == "InvalidParameterValueException" and "role" in str(e).lower() and intento < 11:
                time.sleep(5)
                continue
            raise
    lam.get_waiter("function_active_v2").wait(FunctionName=c.FUNCION)
    lam.get_waiter("function_updated_v2").wait(FunctionName=c.FUNCION)
    return arn


def desplegar_gateway(s, cuenta, arn_lambda):
    iam, ac = s.client("iam"), s.client("bedrock-agentcore-control")
    politica = {"Version": "2012-10-17", "Statement": [
        {"Sid": "InvocarHerramientas", "Effect": "Allow", "Action": "lambda:InvokeFunction", "Resource": arn_lambda}]}
    rol, creado = crear_rol(iam, c.ROL_GATEWAY, "bedrock-agentcore.amazonaws.com", politica, cuenta, "Gateway del agente de siniestros")
    if creado:
        time.sleep(10)  # propagación de IAM

    existente = next((g for g in ac.list_gateways(maxResults=100).get("items", []) if g["name"] == c.GATEWAY), None)
    if existente:
        gateway_id = existente["gatewayId"]
        print(f"  gateway {c.GATEWAY}: ya existía")
    else:
        gateway_id = ac.create_gateway(
            name=c.GATEWAY, roleArn=rol, protocolType="MCP",
            # AWS_IAM: solo entra quien firme la petición con un rol que tenga InvokeGateway.
            # No hay tokens ni contraseñas que repartir a los alumnos.
            authorizerType="AWS_IAM",
            exceptionLevel="DEBUG",  # devuelve el detalle de los errores: útil en un curso
            description="Herramientas de tramitación de siniestros para los agentes del curso",
        )["gatewayId"]
        print(f"  gateway {c.GATEWAY}: creándose")
    gateway = c.esperar("gateway", lambda: ac.get_gateway(gatewayIdentifier=gateway_id))

    herramientas = json.loads((c.LAB / "infra" / "herramientas.json").read_text(encoding="utf-8"))
    configuracion = {"mcp": {"lambda": {"lambdaArn": arn_lambda, "toolSchema": {"inlinePayload": herramientas}}}}
    credenciales = [{"credentialProviderType": "GATEWAY_IAM_ROLE"}]
    destino = next((t for t in ac.list_gateway_targets(gatewayIdentifier=gateway_id, maxResults=100).get("items", []) if t["name"] == c.DESTINO), None)
    if destino:
        destino_id = destino["targetId"]
        ac.update_gateway_target(gatewayIdentifier=gateway_id, targetId=destino_id, name=c.DESTINO,
                                 targetConfiguration=configuracion, credentialProviderConfigurations=credenciales)
    else:
        destino_id = ac.create_gateway_target(gatewayIdentifier=gateway_id, name=c.DESTINO,
                                              description="Lambda con las cinco herramientas de siniestros",
                                              targetConfiguration=configuracion,
                                              credentialProviderConfigurations=credenciales)["targetId"]
    c.esperar("destino de la gateway", lambda: ac.get_gateway_target(gatewayIdentifier=gateway_id, targetId=destino_id))
    return {"id": gateway_id, "arn": gateway["gatewayArn"], "url": gateway["gatewayUrl"]}


def politica_harness(cuenta, arn_gateway):
    """Permisos del rol con el que se ejecutan los agentes.

    Es la política que crea la consola para un harness (la del agente del día 23),
    con dos cambios: los recursos que la consola acota a UN agente aquí valen para
    cualquier harness de la cuenta, porque el rol lo comparten todos los alumnos, y
    se añade el permiso para llamar a nuestra gateway.
    """
    r, a = c.REGION, cuenta
    return {"Version": "2012-10-17", "Statement": [
        {"Sid": "InvocarModelos", "Effect": "Allow",
         "Action": ["bedrock:InvokeModel", "bedrock:InvokeModelWithResponseStream"],
         "Resource": ["arn:aws:bedrock:*::foundation-model/*", f"arn:aws:bedrock:{r}:{a}:*"]},
        {"Sid": "InvocarNuestraGateway", "Effect": "Allow", "Action": "bedrock-agentcore:InvokeGateway", "Resource": arn_gateway},
        {"Sid": "ImagenDelRuntime", "Effect": "Allow",
         "Action": ["ecr-public:GetAuthorizationToken", "sts:GetServiceBearerToken", "ecr:GetAuthorizationToken"], "Resource": "*"},
        {"Sid": "ImagenGestionada", "Effect": "Allow",
         "Action": ["ecr:BatchGetImage", "ecr:GetDownloadUrlForLayer", "ecr:BatchCheckLayerAvailability"],
         "Resource": f"arn:aws:ecr:{r}:*:repository/harness-*"},
        {"Sid": "Trazas", "Effect": "Allow",
         "Action": ["xray:PutTraceSegments", "xray:PutTelemetryRecords", "xray:GetSamplingRules", "xray:GetSamplingTargets"], "Resource": "*"},
        {"Sid": "Registros", "Effect": "Allow",
         "Action": ["logs:CreateLogGroup", "logs:DescribeLogStreams", "logs:CreateLogStream", "logs:PutLogEvents"],
         "Resource": [f"arn:aws:logs:{r}:{a}:log-group:/aws/bedrock-agentcore/runtimes/*",
                      f"arn:aws:logs:{r}:{a}:log-group:/aws/bedrock-agentcore/runtimes/*:log-stream:*"]},
        {"Sid": "ListarGruposDeRegistros", "Effect": "Allow", "Action": "logs:DescribeLogGroups",
         "Resource": f"arn:aws:logs:{r}:{a}:log-group:*"},
        {"Sid": "PoliticaDeRegistros", "Effect": "Allow", "Action": "logs:PutResourcePolicy",
         "Resource": f"arn:aws:logs:{r}:{a}:log-group:/aws/bedrock-agentcore/runtimes/harness_*"},
        {"Sid": "Metricas", "Effect": "Allow", "Action": "cloudwatch:PutMetricData", "Resource": "*",
         "Condition": {"StringEquals": {"cloudwatch:namespace": "bedrock-agentcore"}}},
        {"Sid": "IdentidadDelAgente", "Effect": "Allow",
         "Action": ["bedrock-agentcore:GetWorkloadAccessToken", "bedrock-agentcore:GetWorkloadAccessTokenForJWT"],
         "Resource": [f"arn:aws:bedrock-agentcore:{r}:{a}:workload-identity-directory/default",
                      f"arn:aws:bedrock-agentcore:{r}:{a}:workload-identity-directory/default/workload-identity/harness_*"]},
        {"Sid": "InterpreteDeCodigo", "Effect": "Allow",
         "Action": ["bedrock-agentcore:StartCodeInterpreterSession", "bedrock-agentcore:StopCodeInterpreterSession",
                    "bedrock-agentcore:GetCodeInterpreterSession", "bedrock-agentcore:ListCodeInterpreterSessions",
                    "bedrock-agentcore:InvokeCodeInterpreter"],
         "Resource": f"arn:aws:bedrock-agentcore:{r}:aws:code-interpreter/*"},
        {"Sid": "MemoriaGestionada", "Effect": "Allow",
         "Action": ["bedrock-agentcore:CreateEvent", "bedrock-agentcore:DeleteEvent", "bedrock-agentcore:GetEvent",
                    "bedrock-agentcore:ListEvents", "bedrock-agentcore:RetrieveMemoryRecords"],
         "Resource": f"arn:aws:bedrock-agentcore:{r}:{a}:memory/*"},
    ]}


def configuracion_harness(tramitador, modelo, arn_gateway):
    """La configuración del agente. Es lo que los alumnos rellenan a mano en la consola."""
    return {
        "model": {"bedrockModelConfig": {"modelId": modelo, "temperature": 0.0}},
        "systemPrompt": [{"text": c.prompt_sistema(tramitador)}],
        "tools": [
            {"type": "agentcore_gateway", "name": c.HERRAMIENTA_GATEWAY,
             "config": {"agentCoreGateway": {"gatewayArn": arn_gateway, "outboundAuth": {"awsIam": {}}}}},
            {"type": "agentcore_code_interpreter", "name": "interprete_de_codigo"},
        ],
        # La skill se descarga de este mismo repositorio en cada sesión: para cambiar el
        # procedimiento basta un `git push`, sin tocar el agente.
        "skills": [{"git": {"url": c.REPO_SKILLS, "path": c.RUTA_SKILL}}],
        "maxIterations": 30,
        "timeoutSeconds": 600,
    }


def desplegar_rol_harness(s, cuenta, arn_gateway):
    rol, creado = crear_rol(s.client("iam"), c.ROL_HARNESS, "bedrock-agentcore.amazonaws.com", politica_harness(cuenta, arn_gateway),
                            cuenta, "Rol de ejecución compartido de los agentes de siniestros del curso")
    s.client("iam").put_role_policy(RoleName=c.ROL_HARNESS, PolicyName=c.POLITICA_SERVICIOS,
                                    PolicyDocument=json.dumps(c.politica_servicios()))
    if creado:
        time.sleep(10)
    return rol


def desplegar_harness(s, nombre, tramitador, rol, arn_gateway, modelo):
    """Crea o actualiza un agente. `tramitador` es el identificador con el que firma sus resoluciones."""
    ac = s.client("bedrock-agentcore-control")
    configuracion = configuracion_harness(tramitador, modelo, arn_gateway)
    existente = next((h for h in ac.list_harnesses(maxResults=100).get("harnesses", []) if h["harnessName"] == nombre), None)
    if existente:
        harness_id = existente["harnessId"]
        ac.update_harness(harnessId=harness_id, executionRoleArn=rol, **configuracion)
        print(f"  agente {nombre}: actualizándose")
    else:
        harness_id = ac.create_harness(harnessName=nombre, executionRoleArn=rol, **configuracion)["harness"]["harnessId"]
        print(f"  agente {nombre}: creándose")
    harness = c.esperar(f"agente {nombre}", lambda: ac.get_harness(harnessId=harness_id)["harness"], segundos=600)
    return {"id": harness_id, "arn": harness["arn"], "rol": rol}


def permisos_alumnos(s, cuenta, bucket, arn_lambda):
    """Añade al grupo de los alumnos lo que les falta para hacer la práctica.

    Hoy solo tienen `bedrock:*`, que NO incluye AgentCore (es otro servicio:
    `bedrock-agentcore`). Se añade una política nueva y separada, sin tocar la que
    ya existe, para poder quitarla limpiamente al acabar.
    """
    iam = s.client("iam")
    grupo = None
    for g in iam.get_paginator("list_groups").paginate():
        for candidato in g["Groups"]:
            if c.POLITICA_ALUMNOS_EXISTENTE in iam.list_group_policies(GroupName=candidato["GroupName"])["PolicyNames"]:
                grupo = candidato["GroupName"]
    if not grupo:
        raise SystemExit(f"No encuentro ningún grupo con la política '{c.POLITICA_ALUMNOS_EXISTENTE}'.")
    tablas = [f"arn:aws:dynamodb:{c.REGION}:{cuenta}:table/{c.PREFIJO}-*"]
    politica = {"Version": "2012-10-17", "Statement": [
        {"Sid": "AgentCore", "Effect": "Allow", "Action": "bedrock-agentcore:*", "Resource": "*"},
        {"Sid": "UsarElRolCompartido", "Effect": "Allow", "Action": "iam:PassRole",
         "Resource": f"arn:aws:iam::{cuenta}:role/{c.ROL_HARNESS}",
         "Condition": {"StringEquals": {"iam:PassedToService": "bedrock-agentcore.amazonaws.com"}}},
        # Solo lectura y solo sobre nuestras tablas: los alumnos consultan las resoluciones,
        # pero la única forma de escribir una es a través del agente.
        {"Sid": "ListarTablas", "Effect": "Allow", "Action": "dynamodb:ListTables", "Resource": "*"},
        {"Sid": "LeerNuestrasTablas", "Effect": "Allow",
         "Action": ["dynamodb:DescribeTable", "dynamodb:Scan", "dynamodb:Query", "dynamodb:GetItem"], "Resource": tablas},
        {"Sid": "VerLaLambda", "Effect": "Allow",
         "Action": ["lambda:ListFunctions", "lambda:GetFunction", "lambda:GetFunctionConfiguration"], "Resource": "*"},
        {"Sid": "VerRegistrosYTrazas", "Effect": "Allow",
         "Action": ["logs:Describe*", "logs:Get*", "logs:FilterLogEvents", "logs:StartQuery", "logs:StopQuery", "logs:StartLiveTail",
                    "cloudwatch:Get*", "cloudwatch:List*", "cloudwatch:Describe*", "xray:Get*", "xray:BatchGet*",
                    "application-signals:Get*", "application-signals:List*", "application-signals:BatchGet*"],
         "Resource": "*"},
    ]}
    iam.put_group_policy(GroupName=grupo, PolicyName=c.POLITICA_ALUMNOS, PolicyDocument=json.dumps(politica))
    print(f"  política {c.POLITICA_ALUMNOS} añadida al grupo {grupo}")
    return grupo


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--permisos-alumnos", action="store_true", help="añade al grupo de los alumnos los permisos de la práctica")
    p.add_argument("--agentes-alumnos", type=int, default=0, metavar="N",
                   help="crea además agente_siniestros_alumno1..N ya configurados, por si en clase no da tiempo a crearlos a mano")
    p.add_argument("--modelo", default=c.MODELO, help=f"modelo del agente del formador (por defecto {c.MODELO})")
    args = p.parse_args()

    s, cuenta = c.sesion()
    print("1-2. Datos"); bucket = desplegar_datos(s, cuenta)
    print("3. Lambda"); arn_lambda = desplegar_lambda(s, cuenta, bucket)
    print("4. Gateway"); gateway = desplegar_gateway(s, cuenta, arn_lambda)
    despliegue = {"cuenta": cuenta, "region": c.REGION, "bucket": bucket, "lambda": arn_lambda, "gateway": gateway}
    c.guardar_despliegue(despliegue)
    print("5-6. Agente del formador")
    rol = desplegar_rol_harness(s, cuenta, gateway["arn"])
    despliegue["harness"] = desplegar_harness(s, c.HARNESS_FORMADOR, "formador", rol, gateway["arn"], args.modelo)
    c.guardar_despliegue(despliegue)
    for n in range(1, args.agentes_alumnos + 1):
        desplegar_harness(s, f"agente_siniestros_alumno{n}", f"alumno{n}", rol, gateway["arn"], args.modelo)
    if args.permisos_alumnos:
        print("7. Permisos de los alumnos"); despliegue["grupo_alumnos"] = permisos_alumnos(s, cuenta, bucket, arn_lambda)
        c.guardar_despliegue(despliegue)

    print("\nDesplegado. Datos para la práctica:")
    print(f"  ARN de la gateway : {gateway['arn']}")
    print(f"  Rol de los agentes: {despliegue['harness']['rol']}")
    print(f"  Agente del formador: {c.HARNESS_FORMADOR}")
    print("Prueba: python3 infra/probar.py 2026-0042")


if __name__ == "__main__":
    main()
