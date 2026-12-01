---
name: analizar-imagen
description: Analiza una foto enviada por el cliente con Amazon Rekognition para saber qué aparece en ella y qué texto se lee (modelo del coche, matrícula). Úsala siempre que el mensaje incluya ficheros imagen-N.jpg.
---

# Analizar una foto con Amazon Rekognition

Para cada imagen ejecuta estos dos comandos, cambiando `BUCKET`, `ID` y el nombre
del fichero.

Qué hay en la foto:

```bash
aws rekognition detect-labels --region eu-west-1 --image '{"S3Object":{"Bucket":"BUCKET","Name":"entrada/ID/imagen-1.jpg"}}' --max-labels 10 --min-confidence 80 --query 'Labels[].Name' --output text
```

Qué texto se lee en la foto:

```bash
aws rekognition detect-text --region eu-west-1 --image '{"S3Object":{"Bucket":"BUCKET","Name":"entrada/ID/imagen-1.jpg"}}' --query 'TextDetections[?Type==`LINE` && Confidence>`80`].DetectedText' --output text
```

Cómo usar el resultado:

- Si entre las etiquetas no está `Car` ni `Vehicle`, la foto no es de un coche:
  apúntalo como discrepancia.
- Si el texto leído contiene una matrícula o el nombre de un modelo, compáralo con
  el vehículo del cliente. Si es de **otro** modelo, apúntalo como discrepancia.
- Rekognition **no valora daños**. No digas que has visto una abolladura: di solo
  lo que devuelven los comandos.

Si un comando da error, ignora esa imagen y dilo en el `motivo` del informe.
