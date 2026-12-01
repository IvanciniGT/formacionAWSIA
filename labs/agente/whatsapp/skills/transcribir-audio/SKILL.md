---
name: transcribir-audio
description: Convierte una nota de voz (audio.mp3) en texto con Amazon Transcribe, detectando el idioma hablado. Úsala siempre que el mensaje del cliente incluya un fichero de audio.
---

# Transcribir una nota de voz con Amazon Transcribe

Transcribe trabaja con un fichero que esté en S3 y tarda unos segundos: se lanza
un trabajo y se espera a que termine. Cambia `BUCKET` e `ID`.

Ejecuta este único comando. Lanza el trabajo, espera como máximo dos minutos y
muestra el idioma y el texto:

```bash
TRABAJO="ID-$(date +%s)" && aws transcribe start-transcription-job --region eu-west-1 --transcription-job-name "$TRABAJO" --identify-language --media MediaFileUri=s3://BUCKET/entrada/ID/audio.mp3 --output-bucket-name BUCKET --output-key salida/ID/transcripcion.json --query TranscriptionJob.TranscriptionJobStatus --output text && for i in $(seq 1 24); do ESTADO=$(aws transcribe get-transcription-job --region eu-west-1 --transcription-job-name "$TRABAJO" --query TranscriptionJob.TranscriptionJobStatus --output text); [ "$ESTADO" = COMPLETED ] && break; [ "$ESTADO" = FAILED ] && break; sleep 5; done; echo "ESTADO: $ESTADO"; aws transcribe get-transcription-job --region eu-west-1 --transcription-job-name "$TRABAJO" --query TranscriptionJob.LanguageCode --output text; aws s3 cp s3://BUCKET/salida/ID/transcripcion.json - --region eu-west-1 | python3 -c "import json,sys; print(json.load(sys.stdin)['results']['transcripts'][0]['transcript'])"
```

La salida trae el estado, el idioma (por ejemplo `es-ES` o `fr-FR`) y el texto.

- El idioma del cliente son las dos primeras letras: `es`, `fr`, `en`…
- El texto transcrito sustituye a `mensaje.txt`: trabaja con él como si el cliente
  lo hubiera escrito.

Si el estado no es `COMPLETED`, no inventes lo que dice el audio: la decisión es
`PEDIR_INFORMACION` y se pide al cliente que escriba el mensaje.
