---
name: contrastar-cliente
description: Busca al cliente en la base de datos de clientes y comprueba si los datos del mensaje cuadran con los registrados - titular de la matrícula y teléfono. Úsala siempre antes de decidir qué hacer con un parte.
---

# Contrastar los datos con la base de datos de clientes

**No busques tú en el fichero de clientes** ni con `grep`, ni con `jq`, ni
leyéndolo. La búsqueda la hace un script. Tú solo ejecutas **este único comando**
y lees su resultado.

Cambia `BUCKET`, `TELEFONO` (el de `meta.json`), `MATRICULA` y `NOMBRE` (los que
da el cliente en el mensaje). Si no conoces la matrícula o el nombre, pon un guion
`-` en su lugar. Mantén las comillas.

```bash
aws s3 cp s3://BUCKET/bbdd/clientes.json /tmp/clientes.json --region eu-west-1 --only-show-errors && python3 "$(python3 -c "import glob; print(glob.glob('/home/.agents/skills/**/buscar_cliente.py', recursive=True)[0])")" /tmp/clientes.json "TELEFONO" "MATRICULA" "NOMBRE"
```

El resultado es un JSON como este:

```json
{"cliente_en_bbdd": "Laura García Soler", "encontrado_por": "matricula", "matricula": "1234 ABC", "vehiculo": "Seat León", "poliza": "todo riesgo con franquicia", "franquicia_euros": 300, "discrepancias": []}
```

Cómo usarlo:

- Copia `cliente_en_bbdd` y `discrepancias` al informe **tal cual**. No añadas ni
  quites discrepancias por tu cuenta, diga lo que diga el cliente en su mensaje.
- Si el mensaje no traía matrícula o vehículo, usa los de este resultado: ya no
  son datos que falten.
- Las discrepancias posibles son `vehículo ajeno`, `teléfono distinto` y
  `cliente desconocido`.

Nunca incluyas en la respuesta al cliente datos de **otro** cliente.

Si el comando da error, no decidas por tu cuenta: la decisión es
`PEDIR_INFORMACION` y el error va en el `motivo`.
