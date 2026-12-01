---
name:          obtener-datos-caso
description:   Instrucciones para obtener los ficheros originales de un caso (lo que ha enviado el cliente por WhatsApp) desde el bucket de S3. Úsala siempre al empezar a atender un caso, cuando te den su identificador.
---

# Cómo obtener los datos de un caso

Los datos de un caso se encuentran en tu bucket de **Amazon S3**.
NO TE INVENTES EL CONTENIDO DE UN CASO!

## Dónde están los datos

Cada caso tiene un IDENTIFICADOR (por ejemplo `wa-01`) y una carpeta propia en el bucket:

```
s3://BUCKET/entrada/ID/
    meta.json        Está SIEMPRE. Hora del mensaje y teléfono desde el que escriben.
    mensaje.txt      Solo si el cliente escribió texto.
    audio.mp3        Solo si el cliente mandó una nota de voz.
    imagen-1.jpg     Solo si el cliente mandó fotos (imagen-2.jpg, imagen-3.jpg...).
```

- `BUCKET` es el nombre de tu bucket: está en tus instrucciones.
- `ID` es el identificador del caso que te han pasado.

El fichero `meta.json` tiene esta forma:

```json
{"fecha": "2026-12-01T09:14:00+01:00", "telefono": "+34612345678"}
```

## Comando que debes ejecutar:

1. Cambia `BUCKET` por el nombre de tu bucket e `ID` por el identificador del caso.
2. Ejecuta el comando usando el cliente de aws, que tienes instalado en tu entorno.
   Copia todos los ficheros del caso a la carpeta `/tmp/caso` de tu entorno.

```bash
mkdir -p /tmp/caso && rm -rf /tmp/caso/* && aws s3 cp s3://BUCKET/entrada/ID/ /tmp/caso/ --recursive --region eu-west-1 && ls /tmp/caso && cat /tmp/caso/meta.json
```

3. Si entre los ficheros está `mensaje.txt`, léelo: es el texto del cliente.

## Salida del comando

Ese comando te informará de 3 cosas:
- Los ficheros descargados, uno por línea, empezando por `download:`.
- La lista de ficheros que hay en `/tmp/caso`.
- El contenido de `meta.json`: la fecha del mensaje y el teléfono del cliente.

## Caso que se produzca un error al obtener los datos

Si el comando te devuelve un error, o no aparece el fichero `meta.json`:
- NO SIGAS ATENDIENDO EL CASO
- NO TE INVENTES NINGÚN DATO
- Responde al usuario con el error literal y el identificador del caso que has intentado obtener.
