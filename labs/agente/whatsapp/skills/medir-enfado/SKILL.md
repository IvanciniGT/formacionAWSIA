---
name: medir-enfado
description: Mide con Amazon Comprehend el sentimiento de un texto en español para saber cómo de enfadado está el cliente. Úsala con el texto del mensaje del cliente, ya en español, antes de decidir.
---

# Medir el enfado con Amazon Comprehend

1. Guarda el texto del cliente, **en español**, en `/tmp/ID/texto_es.txt`.
2. Ejecuta:

```bash
aws comprehend detect-sentiment --region eu-west-1 --language-code es --text file:///tmp/ID/texto_es.txt --query '[Sentiment,SentimentScore.Negative]' --output text
```

La salida es el sentimiento (`POSITIVE`, `NEUTRAL`, `NEGATIVE` o `MIXED`) y la
puntuación negativa, de 0 a 1.

Traduce el resultado al campo `enfado` del informe:

| Resultado | `enfado` |
| --- | --- |
| `NEGATIVE` con puntuación negativa de 0,80 o más | `alto` |
| `NEGATIVE` o `MIXED` con menos de 0,80 | `medio` |
| `NEUTRAL` o `POSITIVE` | `bajo` |

Un `enfado` **alto** obliga a `ESCALAR`. Con `medio`, escala solo si además el
cliente amenaza con denunciar o se queja de que no le atienden.

Dar un parte es contar un accidente: es normal que el texto sea algo negativo. Por
eso el umbral es alto.

Si el comando da error, pon `enfado` a `desconocido` y decide leyendo el texto.
