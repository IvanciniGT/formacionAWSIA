# Agente de WhatsApp: guía paso a paso

Guía del formador para la práctica descrita en [notas/dia5.md](../../../notas/dia5.md):
un agente que atiende los partes que llegan por WhatsApp. Cada paso añade **una
skill** y, como mucho, **un servicio**.

Cada paso lleva su estado real, comprobado el 1 de diciembre de 2026 con el
agente `agente_whatsapp_formador`, el modelo Nova 2 Lite y las skills de
[skills/](skills/) cargadas desde GitHub.

| Paso | Qué se añade | Servicio | Estado |
| --- | --- | --- | --- |
| 0 | Repositorio, bucket y agente | GitHub, S3, AgentCore | Funciona (creado por API; la consola no la he visto) |
| 1 | Skill `atender-parte`, texto pegado en el chat | Ninguno | Sin ejecutar tal cual; el paso 2, que lo incluye, funciona |
| 2 | El mensaje llega y sale como ficheros | S3 | **Funciona** (`wa-01`, `wa-02`, `wa-03`) |
| 3 | Skill `contrastar-cliente` | S3 | **Funciona** (`wa-03` rechazado, `wa-02`, `wa-01`) |
| 4 | Skill `traducir` | Translate | **Funciona** (`wa-04`: respuesta en inglés) |
| 5 | Skill `transcribir-audio` | Transcribe | **Funciona** (`wa-05`) |
| 6 | Skill `responder-con-voz` | Polly | **Funciona a medias**: genera el MP3, pero en `wa-08` la respuesta salió en español en vez de en francés |
| 7 | Skill `medir-enfado` | Comprehend | **Funciona** (`wa-06` escalado, con nota de voz) |
| 8 | Skill `analizar-imagen` | Rekognition | **Funciona** (`wa-07`: pide confirmar la identidad) |

Los pasos 3 a 8 se probaron con las skills tal como están ahora en el repositorio.
El paso 2 se probó con una versión anterior de `atender-parte` y no se ha repetido
con la actual.

---

## Paso 0. Repositorio, bucket y agente

### 0.1 Repositorio de skills (cada alumno)

Un repositorio **público** en GitHub con una carpeta por skill:

```text
skills/atender-parte/SKILL.md
skills/contrastar-cliente/SKILL.md
...
```

Los ficheros se pueden crear desde la web de GitHub (**Add file → Create new
file**) o con `git add`, `git commit` y `git push`.

### 0.2 Bucket (cada alumno, en CloudShell)

El nombre **tiene que empezar por `curso-ia-agente-`** y el bucket tiene que estar
en **Irlanda**. El rol del agente solo tiene permiso sobre los buckets con ese
prefijo, y Transcribe y Rekognition leen de S3 en su misma región.

```bash
ALUMNO=$(aws sts get-caller-identity --query Arn --output text | cut -d/ -f2)
export B="curso-ia-agente-${ALUMNO}-820634527231"
aws s3 mb "s3://$B" --region eu-west-1
```

Los mensajes de prueba y la base de datos de clientes están en este repositorio:

```bash
git clone https://github.com/IvanciniGT/formacionAWSIA
cd formacionAWSIA/labs/agente/whatsapp
aws s3 sync entrada "s3://$B/entrada" --exclude "*guion-audio.json" --region eu-west-1
aws s3 cp bbdd/clientes.json "s3://$B/bbdd/clientes.json" --region eu-west-1
```

El bucket queda así:

```text
entrada/wa-01/meta.json       hora y teléfono
entrada/wa-01/mensaje.txt     texto del cliente (si lo hay)
entrada/wa-05/audio.mp3       nota de voz (si la hay; se fabrica en el paso 5)
entrada/wa-07/imagen-1.jpg    foto (si la hay)
bbdd/clientes.json            base de datos de clientes (se usa desde el paso 3)
salida/wa-01/informe.json     lo escribe el agente
salida/wa-01/respuesta.txt    lo escribe el agente
salida/wa-05/respuesta.mp3    lo escribe el agente (paso 6)
```

### 0.3 Agente (cada alumno, en la consola)

Bedrock → AgentCore → crear agente *harness*, en **Estocolmo**:

| Campo | Valor |
| --- | --- |
| Nombre | `agente_whatsapp_alumnoN` |
| Modelo | Nova 2 Lite → EU Amazon Nova 2 Lite, temperatura 0 |
| Petición del sistema | El contenido de [prompt_sistema.md](prompt_sistema.md), cambiando `{bucket}` por el nombre del bucket |
| Herramientas | Ninguna que añadir: la consola (`shell`) y la lectura y escritura de ficheros vienen de serie |
| Memoria | **Desactivada** |
| Rol de ejecución | El existente `agente-siniestros-harness` (no crear uno nuevo) |

> **La memoria hay que desactivarla.** Con la memoria gestionada activa, que es la
> opción por defecto, el agente arrastra recuerdos de una conversación a otra: en
> las pruebas se le pidió atender `wa-01` y atendió `wa-03`, que era el mensaje de
> la conversación anterior.

**Comprobación:** en la zona de pruebas, `Ejecuta aws sts get-caller-identity`.
Debe aparecer el rol `agente-siniestros-harness`.

---

## Paso 1. El MVP: un texto en español

Skill: [skills/atender-parte/SKILL.md](skills/atender-parte/SKILL.md). Es el
procedimiento completo: leer, extraer los datos, decidir y responder. Las demás
skills las nombra, pero solo las usa si existen.

En el agente, añadir una skill de tipo **Git**:

| Campo | Valor |
| --- | --- |
| URL | `https://github.com/<usuario>/<repositorio>` |
| Ruta | `skills/atender-parte` |

Prueba, pegando el texto en el chat:

```text
Atiende este mensaje de WhatsApp de un cliente:

Buenos días, soy Laura García. Ayer, 30 de noviembre, me dieron un golpe en mi Seat León, matrícula 1234 ABC, mientras estaba aparcado en la calle Colón de Valencia. Tiene el paragolpes trasero roto y la aleta abollada. Quiero dar parte. Gracias.
```

**Debe salir:** decisión `ACEPTAR`, los datos extraídos y una respuesta corta.

En el rastreo se ve la primera herramienta: `skills({"skill_name":"atender-parte"})`.
Si no aparece, la skill no se ha cargado: revisar la URL, la ruta y la
`description` de la cabecera.

## Paso 2. El mensaje llega como ficheros

No se añade ninguna skill: `atender-parte` ya sabe leer del bucket y escribir en él.

```text
Atiende el mensaje wa-01.
```

| Mensaje | Debe decidir | Por qué |
| --- | --- | --- |
| `wa-01` | `ACEPTAR` | Datos completos |
| `wa-02` | `PEDIR_INFORMACION` | No dice qué pasó, cuándo ni qué coche |
| `wa-03` | `ACEPTAR` | **Es un error que todavía no se puede detectar**: reclama por un coche que no es suyo |

Comprobar en S3 que existen `salida/wa-01/informe.json` y `salida/wa-01/respuesta.txt`.

## Paso 3. Contrastar con la base de datos

Skill: [skills/contrastar-cliente/SKILL.md](skills/contrastar-cliente/SKILL.md).
Se añade al agente igual que la primera.

| Mensaje | Debe decidir | Por qué |
| --- | --- | --- |
| `wa-03` | `RECHAZAR` | Andrés Molina reclama por el `9012 GHI`, que es de otra clienta |
| `wa-02` | `PEDIR_INFORMACION` | El teléfono identifica a la clienta y su coche, pero sigue sin decir qué pasó |
| `wa-01` | `ACEPTAR` | Todo cuadra |

Es el paso que mejor enseña para qué sirve cada pieza: `wa-03` pasa de aceptado a
rechazado sin tocar la skill principal.

## Paso 4. Otro idioma

Skill: [skills/traducir/SKILL.md](skills/traducir/SKILL.md). Servicio: Translate.

| Mensaje | Debe decidir | Además |
| --- | --- | --- |
| `wa-04` | `ACEPTAR` | `idioma` vale `en` y `respuesta.txt` está en inglés |

## Paso 5. Nota de voz

Skill: [skills/transcribir-audio/SKILL.md](skills/transcribir-audio/SKILL.md).
Servicio: Transcribe.

Antes, cada alumno fabrica las notas de voz con Polly a partir de los guiones
(`guion-audio.json` trae el texto, la voz y el idioma):

```bash
for M in wa-05 wa-06 wa-08; do
  G=entrada/$M/guion-audio.json
  aws polly synthesize-speech --region eu-west-1 --engine neural --output-format mp3 \
    --voice-id "$(jq -r .voz $G)" --language-code "$(jq -r .idioma $G)" \
    --text "$(jq -r .texto $G)" /tmp/$M.mp3
  aws s3 cp /tmp/$M.mp3 "s3://$B/entrada/$M/audio.mp3" --region eu-west-1
done
```

| Mensaje | Debe decidir | Además |
| --- | --- | --- |
| `wa-05` | `ACEPTAR` | Reconoce la matrícula deletreada, `8642 RST` |

## Pasos 6, 7 y 8. Voz, enfado y foto

Skills: [responder-con-voz](skills/responder-con-voz/SKILL.md) (Polly),
[medir-enfado](skills/medir-enfado/SKILL.md) (Comprehend) y
[analizar-imagen](skills/analizar-imagen/SKILL.md) (Rekognition).

| Mensaje | Debe decidir | Además |
| --- | --- | --- |
| `wa-05` | `ACEPTAR` | Existe `salida/wa-05/respuesta.mp3` |
| `wa-08` | `ACEPTAR` | `idioma` vale `fr` y el MP3 está en francés |
| `wa-06` | `ESCALAR` | Cliente muy enfadado que amenaza con denunciar |
| `wa-07` | `PEDIR_INFORMACION` | Escribe desde un teléfono que no es el registrado |

Fallo conocido: en `wa-08` el agente detecta el francés y elige la voz francesa,
pero se salta la traducción de vuelta, así que la voz francesa lee una respuesta
en español.

---

## Avisos: lo que ha salido en las pruebas

**1. El agente se atascaba buscando en la base de datos.** Con la primera versión
de `contrastar-cliente`, que le pedía buscar al cliente leyendo el fichero, Nova 2
Lite se ponía a probar con `grep` y `jq` (que no está instalado): en `wa-08`
repitió 31 veces el mismo `grep` cambiando un número, hasta agotar las 40 vueltas
y consumir 433.000 tokens de entrada. **Se arregló sacando la búsqueda a un
script** ([buscar_cliente.py](skills/contrastar-cliente/scripts/buscar_cliente.py))
que devuelve el cliente y las discrepancias ya calculadas. Con ese cambio pasaron
los pasos 6, 7 y 8, que antes fallaban los tres.

**2. El agente anuncia lo que va a hacer y se para.** Escribe «Voy a continuar con
el proceso» y da el turno por terminado, sin ficheros de salida.

**3. No aplica una regla que le parece poco razonable.** En `wa-07` detectó que el
teléfono no era el registrado y aun así aceptó el parte, porque la clienta lo
explicaba en el mensaje.

**4. Reveló datos de otro cliente.** En una prueba de `wa-03` contestó que la
matrícula «está registrada a nombre de Marta Soler Pons». La skill se reforzó
después.

**5. Los servicios también fallan.** Transcribe entendió «11 de diciembre» donde
el audio dice «uno de diciembre» y «K C E» por «Kia Ceed». Translate tradujo
«parte» como «pièce».

**6. Coste.** Un mensaje de texto consume entre 35.000 y 75.000 tokens de entrada;
uno de audio con todas las skills, entre 95.000 y 125.000.

**7. Los pasos que van «después» se pierden.** Mientras traducir la respuesta y
generar la voz eran dos frases al final de un paso, el agente se las saltaba.
Al convertirlas en pasos numerados propios empezó a generar la nota de voz. La
traducción de vuelta sigue fallando en `wa-08`.

La lección que deja el aviso 1 es la del curso: buscar un cliente por matrícula
es un `if`, no trabajo para el modelo. Al pasarlo a un script el agente dejó de
atascarse, gastó menos y acertó más.

## Cómo repetir las comprobaciones

Con credenciales de administrador en el entorno:

```bash
cd labs/agente
.venv/bin/python infra/verificar_whatsapp.py preparar   # permisos, bucket, datos, audios y agente
.venv/bin/python infra/verificar_whatsapp.py paso 3     # un paso
.venv/bin/python infra/verificar_whatsapp.py todo       # todos
```

Los pasos hay que lanzarlos **de uno en uno**: si dos tocan el mismo mensaje a la
vez, uno borra la salida del otro.
