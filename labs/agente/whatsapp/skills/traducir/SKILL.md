---
name: traducir
description: Traduce un texto de un idioma a otro con Amazon Translate y detecta en qué idioma está escrito. Úsala cuando el mensaje del cliente no esté en español, o cuando haya que pasar una respuesta al idioma del cliente.
---

# Traducir con Amazon Translate

Traduce **siempre** con este comando. No traduzcas de memoria.

1. Guarda el texto que quieres traducir en un fichero, por ejemplo
   `/tmp/ID/a_traducir.txt`.
2. Ejecuta, cambiando `DESTINO` por el código del idioma de destino (`es`, `en`,
   `fr`, `de`, `it`, `pt`…):

```bash
aws translate translate-text --region eu-west-1 --source-language-code auto --target-language-code DESTINO --text file:///tmp/ID/a_traducir.txt --query '[SourceLanguageCode,TranslatedText]' --output text
```

La salida tiene dos partes: el código del idioma detectado y el texto traducido.

- Para **entender al cliente**: `DESTINO` es `es`. Apunta el idioma detectado: es
  el idioma del cliente.
- Para **responderle**: `DESTINO` es el idioma del cliente.

Si el idioma detectado ya es el de destino, usa el texto original.

Si el comando da error, no traduzcas por tu cuenta: sigue con el texto original y
dilo en el `motivo` del informe.
