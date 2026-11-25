# Polly: locución de prueba con SSML

El texto está en [polly_locucion_ssml.xml](polly_locucion_ssml.xml). Cada bloque
prueba una etiqueta y lleva un `<mark>` delante:

| Marca     | Etiquetas                                                         |
|-----------|-------------------------------------------------------------------|
| intro     | `<speak>`, `<p>`, `<s>`, `<sub>`, `<break>`                       |
| pausas    | `<break time>` y `<break strength>`                               |
| prosodia  | `<prosody rate>` y `volume` (sin `pitch`: en neural no va)        |
| idiomas   | `<lang>` en inglés y francés con voz española                     |
| siglas    | `<sub>`, `<say-as interpret-as="characters">`                     |
| numeros   | `<say-as>` cardinal, digits, date y telephone                     |
| fonemas   | `<phoneme>` en IPA                                                |
| cierre    | resumen: mando JSON, recibo JSON                                  |

Todo va envuelto en `<amazon:effect name="drc">`, que existe en neural pero
**no en generativa**.

Solo usa etiquetas que la voz neural admite. Quedan fuera `<emphasis>`,
susurros, `phonation`, `vocal-tract-length`, `auto-breaths` y `max-duration`.

## Escuchar el audio

```bash
cd labs/recursos
aws polly synthesize-speech --engine neural --voice-id Lucia \
  --text-type ssml --text file://polly_locucion_ssml.xml \
  --output-format mp3 locucion.mp3 && afplay locucion.mp3
```

## Ver las marcas

`<mark>` no suena. Sirve para que Polly devuelva, en JSON, el milisegundo en
que cae cada marca. Con eso se sincronizan subtítulos o animaciones.

```bash
aws polly synthesize-speech --engine neural --voice-id Lucia \
  --text-type ssml --text file://polly_locucion_ssml.xml \
  --output-format json --speech-mark-types ssml sentence \
  marcas.json && cat marcas.json
```

## Experimentos

- **Neural contra generativa:** usa `--engine generative`. Primero quita la
  línea `<amazon:effect name="drc">` y su etiqueta de cierre.
- **Romperlo a propósito:** mete `<emphasis>` o `<prosody pitch="high">` y mira si
  Polly da error o lo ignora.
- **Estilo locutor de noticias:** solo existe en algunas voces neurales.
  Pruébalo con Lupe (español de EE. UU.):
  ```xml
  <speak><amazon:domain name="news">Última hora: un formador consigue que Polly diga yéison sin que nadie se queje.</amazon:domain></speak>
  ```
- **`<w>`:** en castellano apenas se nota. Pruébalo con una voz inglesa, por
  ejemplo Matthew:
  ```xml
  <speak>I <w role="amazon:VB">read</w> every day. Yesterday I <w role="amazon:VBD">read</w> the docs.</speak>
  ```

## Versión en inglés

[polly_locucion_ssml_en.xml](polly_locucion_ssml_en.xml) tiene los mismos
bloques y marcas, adaptados al inglés. `<lang>` cambia a castellano y francés,
`<phoneme>` juega con «GIF» y «JSON», y `<say-as>` usa la fecha en formato
estadounidense y un ordinal. Usa una voz inglesa neural:

```bash
aws polly synthesize-speech --engine neural --voice-id Matthew \
  --text-type ssml --text file://polly_locucion_ssml_en.xml \
  --output-format mp3 locucion_en.mp3 && afplay locucion_en.mp3
```
