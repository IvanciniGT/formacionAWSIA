---
name:          contrastar-cliente
description:   Instrucciones para buscar al cliente en la base de datos de clientes y comprobar si los datos del mensaje cuadran con los registrados (titular de la matrícula y teléfono). Úsala siempre antes de decidir qué hacer con un caso.
---

# Cómo contrastar los datos con la base de datos de clientes

La búsqueda la hace un script.
NO BUSQUES TÚ EN EL FICHERO DE CLIENTES! Ni con grep, ni con jq, ni leyéndolo.

## Comando que debes ejecutar:

1. Ten a mano el TELEFONO (el de `/tmp/caso/meta.json`) y la MATRICULA y el NOMBRE que da el cliente.
2. Si no conoces la matrícula o el nombre, pon un guion `-` en su lugar.
3. Ejecuta el comando, manteniendo las comillas:

```bash
aws s3 cp s3://curso-ia-agente-bbdd-820634527231/clientes.json /tmp/clientes.json --region eu-west-1 --only-show-errors && python3 "$(python3 -c "import glob; print(glob.glob('/home/.agents/skills/**/buscar_cliente.py', recursive=True)[0])")" /tmp/clientes.json "TELEFONO" "MATRICULA" "NOMBRE"
```

## Salida del comando

Ese comando te devuelve un JSON como este:

```json
{"cliente_en_bbdd": "Laura García Soler", "encontrado_por": "matricula", "matricula": "1234 ABC", "vehiculo": "Seat León", "poliza": "todo riesgo con franquicia", "franquicia_euros": 300, "discrepancias": []}
```

- `cliente_en_bbdd`: el nombre registrado del cliente, o `null` si no existe.
- `discrepancias`: puede traer `vehículo ajeno`, `teléfono distinto` o `cliente desconocido`.

## Cómo debes usar el resultado

- Copia `cliente_en_bbdd` y `discrepancias` al informe TAL CUAL.
- NO añadas ni quites discrepancias por tu cuenta, diga lo que diga el cliente en su mensaje.
- Si el mensaje no traía matrícula o vehículo, usa los de este resultado: ya no son datos que falten.
- NUNCA incluyas en la respuesta al cliente datos de OTRO cliente.

## Caso que se produzca un error al contrastar

Si el comando te devuelve un error:
- NO BUSQUES AL CLIENTE POR TU CUENTA
- La decisión del caso será `PEDIR_INFORMACION`
- Guarda en tu memoria que hemos tenido un error al contrastar el cliente, para luego generar un informe.
