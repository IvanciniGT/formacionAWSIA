---
name: responder-con-voz
description: Convierte la respuesta al cliente en una nota de voz MP3 con Amazon Polly, en el idioma del cliente, y la guarda en el bucket. Úsala solo cuando el cliente haya escrito con una nota de voz (canal audio).
---

# Responder con una nota de voz con Amazon Polly

Solo si el canal es `audio`. Si el cliente escribió texto, **no generes audio**.

1. La respuesta, ya en el idioma del cliente, debe estar en
   `/tmp/ID/respuesta.txt`. Sin símbolos, sin listas y sin emojis: se va a leer en
   voz alta.
2. Elige la voz según el idioma del cliente:

| Idioma | Voz |
| --- | --- |
| `es` | `Lucia` |
| `en` | `Amy` |
| `fr` | `Lea` |
| `de` | `Vicki` |
| `it` | `Bianca` |
| `pt` | `Ines` |

   Si el idioma no está en la tabla, no generes audio y dilo en el `motivo`.

3. Ejecuta, cambiando `VOZ`, `BUCKET` e `ID`:

```bash
aws polly synthesize-speech --region eu-west-1 --engine neural --voice-id VOZ --output-format mp3 --text file:///tmp/ID/respuesta.txt /tmp/ID/respuesta.mp3 --query RequestCharacters --output text && aws s3 cp /tmp/ID/respuesta.mp3 s3://BUCKET/salida/ID/respuesta.mp3 --region eu-west-1
```

El audio queda en `s3://BUCKET/salida/ID/respuesta.mp3`. Díselo al usuario.

Si el comando da error, deja solo la respuesta en texto y dilo en el `motivo`.
