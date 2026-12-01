---
name:          responder-con-voz
description:   Instrucciones para convertir la respuesta al cliente en una nota de voz MP3 en su idioma y guardarla en el bucket. Úsala solo cuando el cliente haya contactado con una nota de voz (canal audio).
---

# Cómo responder con una nota de voz

Vas a usar **Amazon Polly**.
SOLO SI EL CANAL ES `audio`. Si el cliente escribió texto, NO GENERES AUDIO!

## Comando que debes ejecutar:

1. La respuesta, YA EN EL IDIOMA DEL CLIENTE, debe estar en `/tmp/caso/respuesta.txt`.
   Sin símbolos, sin listas y sin emojis: se va a leer en voz alta.
2. Elige la VOZ según el idioma del cliente:

   | Idioma | Voz      |
   |--------|----------|
   | `es`   | `Lucia`  |
   | `en`   | `Amy`    |
   | `fr`   | `Lea`    |
   | `de`   | `Vicki`  |
   | `it`   | `Bianca` |
   | `pt`   | `Ines`   |

3. Ejecuta el comando, cambiando `VOZ`, `BUCKET` e `ID`:

```bash
aws polly synthesize-speech --region eu-west-1 --engine neural --voice-id VOZ --output-format mp3 --text file:///tmp/caso/respuesta.txt /tmp/caso/respuesta.mp3 --query RequestCharacters --output text && aws s3 cp /tmp/caso/respuesta.mp3 s3://BUCKET/salida/ID/respuesta.mp3 --region eu-west-1
```

## Salida del comando

Ese comando te informará de 2 cosas:
- El número de caracteres locutados.
- La confirmación de la subida a `s3://BUCKET/salida/ID/respuesta.mp3`.

## Caso que se produzca un error al generar la voz

Si el idioma no está en la tabla o el comando te devuelve un error:
- NO GENERES EL AUDIO DE OTRA FORMA
- Deja solo la respuesta en texto
- Guarda en tu memoria que hemos tenido un error al generar la voz, para luego generar un informe.
