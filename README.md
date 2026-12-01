# Inteligencia artificial en AWS

## Bienvenida

Hola, bienvenido o bienvenida al curso. Soy Iván Osuna y voy a ser tu formador
durante las próximas jornadas.

Recorremos la inteligencia artificial en AWS de abajo arriba: primero qué es
realmente un modelo, cómo aprende y por qué los LLM funcionan como funcionan;
después, los servicios que AWS ofrece para cada nivel —servicios
preentrenados, Amazon Bedrock, Amazon SageMaker e infraestructura propia— y,
al final, cómo gobernar todo eso con responsabilidad.

En este repositorio tienes todo lo del curso: el temario, las notas de cada
jornada y la guía de prácticas.

| Dato           | Valor                                                              |
|----------------|--------------------------------------------------------------------|
| Duración       | 30 horas, en varias jornadas                                       |
| Notas de clase | [notas/](notas/), un fichero por día                               |
| Prácticas      | [labs/guia-practica-ia-aws.md](labs/guia-practica-ia-aws.md)       |
| Agente         | [labs/agente/](labs/agente/README.md): un agente que tramita siniestros |

---

## Acceso al entorno

Trabajamos todos en la misma cuenta de AWS, cada uno con su usuario.

| Dato         | Valor                                                    |
|--------------|----------------------------------------------------------|
| URL          | <https://820634527231.signin.aws.amazon.com/console>     |
| ID de cuenta | `820634527231`                                           |
| Usuario      | el `alumnoN` que tienes asignado en la tabla de abajo    |
| Contraseña   | la que te indique el formador                            |

### Usuarios

| Usuario    | Quién                |
|------------|----------------------|
| `alumno1`  | Francisco Joaquín L. |
| `alumno2`  | Álvaro L.            |
| `alumno3`  | Montserrat R.        |
| `alumno4`  | José Manuel S.       |
| `alumno5`  | Francisco Martín T.  |
| `alumno6`  | Andrés N.            |
| `alumno7`  | Elena S.             |
| `alumno8`  | Mario A.             |
| `alumno9`  | José Ignacio L.      |
| `alumno10` | Víctor A.            |
| `alumno11` | David D.             |
| `alumno12` | Raul.                |
| `alumno16` | Iván O. (formador)   |

Los usuarios `alumno12` a `alumno15` quedan libres.

### Regiones

| Región                          | Servicios                                                      |
|---------------------------------|----------------------------------------------------------------|
| Europa (Estocolmo) `eu-north-1` | Amazon Bedrock: modelos, *guardrails*, agentes y RAG           |
| Europa (Irlanda) `eu-west-1`    | Comprehend, Translate, Polly, Rekognition, Textract, Transcribe |

### Normas de uso

- **Es una cuenta compartida.** Pon tu número de alumno en el nombre de todo
  lo que crees: `guardrail-alumno5`, `kb-alumno5`.
- **No crees bases de conocimiento con OpenSearch sin servidor.** Usa S3
  Vectors: OpenSearch se cobra por hora aunque no se use.
- **Usa modelos baratos**, Amazon Nova Micro o Nova 2 Lite, salvo que se
  indique otra cosa.
- **Al terminar cada práctica, borra lo que hayas creado.**

---

## Temario

### Módulo A. Estrategia de IA en AWS

- El stack de IA de Amazon.
- Servicios de aplicación.
- Plataformas de Machine Learning.
- Infraestructura para IA.
- Criterios arquitectónicos para elegir cada alternativa.

### Módulo B. Servicios de IA preentrenados

- Amazon Rekognition: análisis de imágenes y vídeo.
- Amazon Comprehend: procesamiento del lenguaje natural.
- Amazon Translate: traducción.
- Amazon Polly: síntesis de voz.
- Amazon Transcribe: reconocimiento de voz.
- Amazon Textract: extracción de información documental.

### Módulo C. IA generativa con Amazon Bedrock

- Modelos fundacionales.
- Aplicaciones generativas sin administrar infraestructura de inferencia.
- *Prompt engineering*.
- Personalización de modelos.
- Agentes.
- Bases de conocimiento y RAG.
- *Guardrails*.
- Herramientas y servicios avanzados de Bedrock.

### Módulo D. Infraestructura para IA

- IA pública frente a modelos *open-weight*.
- Ventajas y limitaciones de la IA privada.
- Elección de infraestructura: CPU y GPU.
- Instalación de Ollama.
- Selección de LLM desde Hugging Face.
- Configuración y parametrización de modelos.
- Casos de uso de IA privada.

### Módulo E. Amazon SageMaker

- Ciclo de vida del Machine Learning.
- Preparación de datos, entrenamiento, despliegue y monitorización.
- SageMaker Canvas.
- SageMaker Studio y cuadernos Jupyter.
- SageMaker AI y SageMaker Unified Studio.

### Módulo F. Ética y gobernanza

- Sesgos y limitaciones de los modelos.
- IA responsable.
- Seguridad y privacidad.
- Gobierno de modelos y datos.
- Servicios de seguridad de AWS.
