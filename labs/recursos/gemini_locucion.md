# Gemini TTS: locución con etiquetas expresivas

Es la contrapartida de la [locución de Polly](polly_locucion_ssml.md). El texto
está en [gemini_locucion.txt](gemini_locucion.txt).

## En qué se diferencia de Polly

Polly trabaja con **SSML**: XML estándar que dice cómo se lee cada palabra.
Gemini TTS **no usa SSML**. Usa dos cosas:

- **Etiquetas en línea entre `<...>`** para sonidos y gestos puntuales: una
  risa, un bostezo, un suspiro.
- **El estilo, en lenguaje natural,** dentro de `speech_metadata.style`. Ahí
  se describe el tono de toda la locución.

Tampoco hay `<sub>` ni `<say-as>`. Si quieres que diga «yéison» o
«Amazon Web Services», lo escribes así en el texto.

## Etiquetas que usa el texto

| Tipo | Etiquetas |
|---|---|
| Sonidos | `<yawn>`, `<laugh>`, `<chuckle>`, `<giggle>`, `<snicker>`, `<sigh>`, `<breath>`, `<phew>`, `<gasp>`, `<groan>`, `<cough>`, `<sneeze>`, `<throat-clearing>`, `<tsk>`, `<cheer>` |
| Forma de hablar | `<whispers>`, `<shout>` |
| Pausas | `<short pause>`, `<long pause>` |

La página de la Gemini API documenta además `<cry>`, `<sob>`, `<scream>`,
`<snort>`, `<hiss>`, `<growl>`, `<moan>`, `<pant>` y otras, para quien quiera
seguir jugando.

## Lanzarlo

Hace falta `GEMINI_API_KEY`. El modelo detecta el idioma solo, así que no se
indica el castellano en ninguna parte.

```bash
cd labs/recursos

jq -n --rawfile texto gemini_locucion.txt '{
  model: "gemini-3.8-flash-tts",
  input: [{type: "user_input", content: [{type: "text", text: $texto,
    annotations: [{type: "speech_metadata",
      style: "Locutor de radio matinal en castellano de España, simpático y algo dormido, con ritmo de humor"}]}]}],
  response_format: {type: "audio"},
  generation_config: {speech_config: [{voice: "Kore"}]}
}' > peticion.json

curl -s https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" -H "Content-Type: application/json" \
  -d @peticion.json > respuesta.json

jq -r '.steps[].content[]? | select(.data) | .data' respuesta.json \
  | base64 --decode > locucion_gemini.wav && afplay locucion_gemini.wav
```

La salida es WAV a 24 kHz, mono, 16 bits. Si `respuesta.json` no trae audio,
léelo: el error viene ahí. **Mando JSON, recibo JSON**: el audio viaja dentro,
en base64.

## Experimentos

- **Cambiar solo el `style`** sin tocar el texto: «presentador de documental
  de naturaleza», «comentarista de fútbol», «muy aburrido». Así se ve qué
  aporta el estilo y qué aportan las etiquetas.
- **Cambiar de voz:** `Kore`, `Puck`, `Charon`, `Fenrir`…
- **Quitar todas las etiquetas** y dejar solo el estilo. ¿Se ríe igual?

## Ojo

- La API de Gemini cambia rápido. Esto está sacado de la documentación de
  noviembre de 2026 (modelo `gemini-3.8-flash-tts`, API `interactions`).
  Si falla, comprueba el nombre del modelo y la forma de la petición.
- Cloud Text-to-Speech también tiene voces Gemini, pero allí las etiquetas van
  **entre corchetes** (`[sigh]`, `[laughing]`, `[whispering]`…) y no documenta
  el bostezo. El texto de aquí es para la Gemini API.
