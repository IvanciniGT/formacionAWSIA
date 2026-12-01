---
name: contrastar-cliente
description: Busca al cliente en la base de datos de clientes (clientes.json) y comprueba si los datos del mensaje cuadran con los registrados - titular de la matrícula y teléfono. Úsala siempre antes de decidir qué hacer con un parte.
---

# Contrastar los datos con la base de datos de clientes

La base de datos es un fichero JSON en tu bucket. Cada cliente tiene `nombre`,
`matricula`, `vehiculo`, `telefono`, `poliza` y `franquicia_euros`.

## Paso 1. Descarga y lee la base de datos

```bash
aws s3 cp s3://BUCKET/bbdd/clientes.json /tmp/clientes.json --region eu-west-1 && cat /tmp/clientes.json
```

## Paso 2. Busca al cliente

Por este orden:

1. Por `matricula`, si el mensaje la trae. Compara sin espacios ni guiones.
2. Si no hay matrícula, por `telefono`: el de `meta.json`, comparando solo las
   cifras (sin `+`, espacios ni guiones).

Si lo encuentras por teléfono, la matrícula y el vehículo de ese cliente valen
como datos del mensaje: ya no faltan.

## Paso 3. Compara el teléfono, siempre

Aunque hayas encontrado al cliente por la matrícula, compara **cifra a cifra** el
teléfono de `meta.json` con el `telefono` registrado de ese cliente.

Si no son iguales, hay una discrepancia de tipo «teléfono distinto». Da igual la
explicación que dé el cliente en el mensaje («escribo desde el móvil de mi
marido»): esa explicación no se puede comprobar y no elimina la discrepancia.

## Paso 4. Apunta las discrepancias

- **Vehículo ajeno**: el nombre que da el cliente en el mensaje no es el del
  titular de la matrícula por la que reclama. Un nombre abreviado («Laura García»
  por «Laura García Soler») **no** es discrepancia.
- **Teléfono distinto**: el teléfono de `meta.json` no es el registrado para ese
  cliente.
- **Cliente desconocido**: no aparece ni por matrícula ni por teléfono.

## Paso 5. Devuelve el resultado

Para el informe:

- `cliente_en_bbdd`: el `nombre` registrado del cliente encontrado, o `null`.
- `discrepancias`: la lista de discrepancias, o vacía.

Nunca incluyas en la respuesta al cliente datos de **otro** cliente: ni su nombre,
ni su teléfono, ni su póliza.
