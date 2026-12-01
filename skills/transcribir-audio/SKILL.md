---
name:          transcribir-audio
description:   Instrucciones para convertir una nota de voz (audio.mp3) en texto, detectando el idioma en el que habla el cliente. Úsala siempre que el caso incluya un fichero de audio.
---

# Cómo transcribir una nota de voz

Vas a usar **Amazon Transcribe**.
NO TE INVENTES LO QUE DICE EL AUDIO!

## Comando que debes ejecutar:

1. Cambia `BUCKET` por el nombre de tu bucket e `ID` por el identificador del caso.
2. Ejecuta este ÚNICO comando. Lanza la transcripción y espera hasta dos minutos a que termine.

```bash
TRABAJO="ID-$(date +%s)" && aws transcribe start-transcription-job --region eu-west-1 --transcription-job-name "$TRABAJO" --identify-language --media MediaFileUri=s3://BUCKET/entrada/ID/audio.mp3 --output-bucket-name BUCKET --output-key salida/ID/transcripcion.json --query TranscriptionJob.TranscriptionJobStatus --output text && for i in $(seq 1 24); do ESTADO=$(aws transcribe get-transcription-job --region eu-west-1 --transcription-job-name "$TRABAJO" --query TranscriptionJob.TranscriptionJobStatus --output text); [ "$ESTADO" = COMPLETED ] && break; [ "$ESTADO" = FAILED ] && break; sleep 5; done; echo "ESTADO: $ESTADO"; aws transcribe get-transcription-job --region eu-west-1 --transcription-job-name "$TRABAJO" --query TranscriptionJob.LanguageCode --output text; aws s3 cp s3://BUCKET/salida/ID/transcripcion.json - --region eu-west-1 | python3 -c "import json,sys; print(json.load(sys.stdin)['results']['transcripts'][0]['transcript'])"
```

## Salida del comando de transcripción

Ese comando te informará de 3 cosas:
- El estado final: `ESTADO: COMPLETED` si ha ido bien.
- El idioma detectado, por ejemplo `es-ES` o `fr-FR`. El idioma del cliente son las dos primeras letras.
- El texto transcrito.

El texto transcrito es el mensaje del cliente: trabaja con él como si lo hubiera escrito.

## Caso que se produzca un error al transcribir

Si el estado no es `COMPLETED` o el comando da un error:
- NO TE INVENTES EL CONTENIDO DEL AUDIO
- La decisión del caso será `PEDIR_INFORMACION`: se pide al cliente que escriba el mensaje
- Guarda en tu memoria que hemos tenido un error al transcribir, para luego generar un informe.
