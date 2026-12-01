---
name:          analizar-imagen
description:   Instrucciones para analizar una foto enviada por el cliente y saber qué aparece en ella y qué texto se lee (modelo del coche, matrícula). Úsala siempre que el caso incluya ficheros imagen-1.jpg, imagen-2.jpg...
---

# Cómo analizar una foto

Vas a usar **Amazon Rekognition**.
NO DESCRIBAS LA FOTO POR TU CUENTA!

## Comandos que debes ejecutar:

1. Cambia `BUCKET` por el nombre de tu bucket, `ID` por el identificador del caso y `imagen-1.jpg` por el fichero.
2. Ejecuta el comando que dice QUÉ HAY en la foto:

```bash
aws rekognition detect-labels --region eu-west-1 --image '{"S3Object":{"Bucket":"BUCKET","Name":"entrada/ID/imagen-1.jpg"}}' --max-labels 10 --min-confidence 80 --query 'Labels[].Name' --output text
```

3. Ejecuta el comando que dice QUÉ TEXTO SE LEE en la foto:

```bash
aws rekognition detect-text --region eu-west-1 --image '{"S3Object":{"Bucket":"BUCKET","Name":"entrada/ID/imagen-1.jpg"}}' --query 'TextDetections[?Type==`LINE` && Confidence>`80`].DetectedText' --output text
```

## Salida de los comandos

- El primero devuelve etiquetas en inglés. Ejemplo: `Car  Vehicle  Bumper  Wheel`
- El segundo devuelve el texto legible. Ejemplo: `LEON`

## Cómo debes usar el resultado

- Si entre las etiquetas NO está `Car` ni `Vehicle`, la foto no es de un coche: apúntalo como discrepancia.
- Si el texto leído es una matrícula o un modelo, compáralo con el vehículo del cliente.
  Si es de OTRO vehículo, apúntalo como discrepancia.
- Rekognition NO valora daños. NO digas que has visto una abolladura.

## Caso que se produzca un error al analizar la foto

Si un comando te devuelve un error:
- NO DESCRIBAS LA FOTO POR TU CUENTA
- Ignora esa imagen y sigue con el caso
- Guarda en tu memoria que hemos tenido un error al analizar la imagen, para luego generar un informe.
