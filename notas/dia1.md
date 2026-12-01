# Día 1

> **De qué va el día:** qué es (de verdad) una IA, por qué las redes neuronales lo han petado, cuánto cuesta crear y ejecutar un modelo, y por qué para meter IA en un negocio acabamos tirando de un cloud como AWS.

**Contenido**

1. [IA: Inteligencia Artificial](#ia-inteligencia-artificial)
2. [Machine Learning](#machine-learning)
3. [Los algoritmos de Machine Learning](#los-algoritmos-de-machine-learning)
4. [Modelos generativos](#modelos-generativos)
5. [Modelos](#modelos)
6. [Elegir bien el modelo](#elegir-bien-el-modelo)
7. [Ejemplo: un sistema de reclamaciones](#ejemplo-un-sistema-de-reclamaciones)
8. [Qué necesito, y qué me da AWS](#qué-necesito-y-qué-me-da-aws)
9. [El coste real: el TCO](#el-coste-real-el-tco)
10. [Modelos de proyecto](#modelos-de-proyecto)
11. [Agente de IA](#agente-de-ia)
12. [Spoiler: las IAs no son deterministas](#spoiler-las-ias-no-son-deterministas)
13. [Ideas clave del día](#ideas-clave-del-día)

El hilo del día, de un vistazo:

```mermaid
flowchart LR
    SE["Sistemas expertos<br/>(reglas: IFs)"] --> ML["Machine Learning<br/>(aprende de datos)"]
    ML --> DL["Deep Learning<br/>(redes neuronales)"]
    DL --> TR["Transformers<br/>(2017)"]
    TR --> GEN["Modelos generativos<br/>(ChatGPT, 2022)"]
    GEN --> AG["Agentes de IA<br/>(hoy)"]
```

---

## IA: Inteligencia Artificial

¿Qué es una IA? Lo que salió en clase:

- Algoritmos que piensan por nosotros.
- BBDD de experiencias.
- Aprender sobre datos... aprende sobre lo que escribimos.
- Aprendizaje y razonamiento.
- Herramienta que tiene acceso a muchos datos y que puede dar soluciones mucho más rápido que otras.
- Máquina que intenta simular la inteligencia humana.

**ESO SÍ LO TENEMOS CLARO:** ha transformado la forma en la que trabajamos hoy en día... iría más: la forma en la que **vivimos el día a día**... ¡y la forma en la que **pensamos**!

### Afinando la definición

Nos quedamos con la última: *máquina que intenta simular la inteligencia humana*. Pero hay que matizarla:

- La máquina es la COMPUTADORA... y con ella llevamos más de un siglo.
- Las IAs tienen que ver más con los PROGRAMAS (la herramienta) que corren sobre la computadora.

> **Una IA es un programa que corre sobre una computadora, intentando simular cadenas de razonamiento humano.**

Lo que buscamos son programas capaces de hacer de forma AUTÓNOMA trabajos que antes hacían los humanos... pero trabajos que requieren **razonamiento para la toma de decisiones**.

### De dónde venimos: los sistemas expertos

A lo largo de los años (décadas) el concepto de IA ha ido evolucionando.
Antiguamente, a lo que llamábamos IA eran los **sistemas expertos**.

Los sistemas expertos eran programas diseñados para imitar la toma de decisiones de un experto humano en un dominio específico. Se basaban en reglas y hechos predefinidos, y podían resolver problemas bien estructurados, pero tenían dificultades para manejar situaciones nuevas o inciertas.

Básicamente hablamos de programas llenos de IFs (condicionales) que seguían reglas predefinidas para tomar decisiones.

Esto tenía limitaciones importantes:

- Estábamos condicionados por las reglas predefinidas por el equipo de expertos con los que se diseñaba el sistema.
- No podían aprender de nuevas experiencias y, por ende, su conocimiento quedaba limitado a lo que se había programado inicialmente.
- No se adaptaban bien a cambios en el entorno ni a situaciones que no estuvieran contempladas en sus reglas.

En un momento dado aparece una nueva disciplina en el mundo de las ciencias de la computación y la inteligencia artificial: el aprendizaje automático (*Machine Learning*).

---

## Machine Learning

*(Un poquito más allá de mediados del siglo pasado.)*

Son técnicas con las cuales buscamos crear **programas que son desarrollados íntegramente por otros programas**.
Los humanos nos quitamos de en medio... en lo referente a la programación.

Los humanos nos limitamos a decirle al programa «programador» (el que va a programar al programa que hará las tareas simulando razonamientos humanos):

- Qué tipo de **algoritmo** debe usar para crearlo.
- Algunos **parámetros** adicionales que queremos que tenga en cuenta.

```mermaid
flowchart LR
    H["Humanos<br/>(elegimos algoritmo y parámetros)"] --> P
    D[("DATOS")] --> P["Programa «programador»<br/>(algoritmo de Machine Learning)"]
    P --> M["IA / MODELO<br/>(otro programa, creado por el «programador»)"]
```

El programa resultante aprende de los datos para ser muy eficiente en la tarea que se le asigna: una tarea que requiere razonamiento y toma de decisiones, similar a lo que haría un humano experto en ese dominio.

Hoy en día, cuando hablamos de IA, nos referimos a Machine Learning.
Y ya no hay expertos codificando reglas explícitas: ahora los programas aprenden solos a partir de los datos que se les proporcionan.

| | Sistemas expertos | Machine Learning |
|---|---|---|
| ¿Quién escribe el programa? | Humanos (expertos + programadores) | Otro programa |
| ¿De dónde sale el conocimiento? | De reglas explícitas (IFs) | De los datos |
| ¿Aprende cosas nuevas? | No: sabe lo que se le programó | Sí: con más datos |
| ¿Situaciones no previstas? | Mal | Generaliza (mejor o peor) |

### Los humanos también aprendemos así

Los humanos también aprendemos de datos... Es una de las formas en las que aprendemos, no la única:

1. **De los datos.** Esto es Machine Learning.
   - Si me dicen que un niño pesa 3 kg, ¿qué edad tiene? ¿Estimación?
     - Menos de 1 año.
     - En torno a 1 mes.
     - Recién nacido.
   - Un coche familiar nuevo de unos 120 CV, de gasolina, de gama media, ¿cuánta pasta cuesta?
     - ~30k
     - ~35k

   Nadie nos ha dado una regla para contestar: hemos visto muchos niños y muchos coches, y de ahí estimamos.

2. **Por cabezonería.** Intentamos hacer las cosas de una forma y, si no salen, las intentamos hacer de otra... hasta que lo conseguimos. **Hoy en día estamos aquí:** es lo que permiten los [AGENTES de IA](#agente-de-ia).

---

## Los algoritmos de Machine Learning

Con estos algoritmos se escriben esos programas que la gente que no está metida en el mundillo llama IAs. Dentro del mundillo, a estos programas se les llama **MODELOS**.

Hay muchos de estos algoritmos:

- Regresión lineal.
- Árboles de decisión.
- Máquinas de soporte vectorial (SVM).
- K-vecinos más cercanos (KNN).
- **Redes neuronales** ← ¡ESTO ES LO QUE LO HA PETADO!

Los otros algoritmos (hay más de cien) no lo hacían mal... Pero las redes neuronales han revolucionado el campo por su capacidad de aprender representaciones complejas de los datos y de generalizar mejor en tareas difíciles.

### Deep Learning

El Deep Learning es una subárea del Machine Learning que se centra en el uso de redes neuronales profundas, es decir, redes neuronales muy complejas.

```mermaid
flowchart TB
    subgraph IA["Inteligencia Artificial"]
        subgraph ML["Machine Learning"]
            subgraph DL["Deep Learning (redes neuronales profundas)"]
                T["Transformers"]
            end
        end
    end
```

### El punto de inflexión: los Transformers (2017)

Dentro de este mundillo del Deep Learning hubo un punto de inflexión: **2017**.
Google publica un artículo, *"Attention Is All You Need"*, que introduce una arquitectura para el diseño de redes neuronales basada en el mecanismo de atención, conocida como **Transformer**.
Esto lo cambia todo.

Y es curioso... porque ningún humano sabe bien, a día de hoy, cómo funciona internamente un Transformer. Ni por qué funciona tan bien en tantas tareas diferentes.
PERO FUNCIONAN increíblemente bien en una amplia variedad de tareas, desde traducción automática hasta generación de texto y reconocimiento de imágenes.

El Transformer nace precisamente para TRADUCIR. Y Google, basándose en esa arquitectura, crea poco después un primer gran modelo: BERT (*Bidirectional Encoder Representations from Transformers*), que acaba dentro de su BUSCADOR.

Hasta entonces había grandes problemas en la forma en la que trabajaban las redes neuronales:

1. **Solo miraban hacia atrás.** Cuando procesaban un elemento de información, solo tenían en cuenta los elementos que habían procesado hasta ese momento. Se perdían mucho.

   > Es como si intento entender una fotografía mirando un punto de la fotografía y los "píxeles" anteriores a ese.

   ```text
   XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
   XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
   XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
   XXXXXXXXXXXXXXXXO...............      X = lo que ya he visto
   ................................      O = donde estoy
   ................................      . = lo que NO puedo mirar
   ................................
   ................................
   ................................
   ```

2. **Iban perdiendo mucha memoria.** Volviendo al ejemplo de la foto y los píxeles, iban píxel a píxel:
   - Cuando estaban con el píxel 2, tenían en cuenta el píxel 1, además del 2. Y eso daba un resultado (una interpretación).
   - Cuando estaban con el píxel 3, no tenían en cuenta los píxeles 1 y 2... solo la *interpretación* de los píxeles 1 y 2.
   - Cuando iban por el píxel 400, tenían en cuenta solo la interpretación de los píxeles anteriores, pero no los píxeles individuales. Para ese momento, el modelo ya se había olvidado de lo que había en los primeros píxeles... solo le quedaba un recuerdo de ellos.

Esta forma de trabajo es la que cambia el modelo transformador: analiza la foto, un texto, un audio o cualquier secuencia de datos **en su totalidad**, prestando atención a todas las partes relevantes al mismo tiempo, sin perder información importante de los elementos anteriores.

Casi todas las redes neuronales de hoy en día (el 90 % de ellas) utilizan algún tipo de mecanismo de atención inspirado en los Transformers, ya que permite manejar secuencias largas de datos sin perder información importante y con una capacidad de generalización mucho mayor que los modelos anteriores.

### El otro hito: ChatGPT

Esto fue un hito... pero hubo otro: **ChatGPT** (finales de 2022).
Pero no tanto ChatGPT como otra cosa que había dentro de ChatGPT, y que ni siquiera habían pensado o creado los de OpenAI:
el USAR este tipo de programas para algo que hasta entonces no habíamos imaginado: **GENERAR DATOS NUEVOS**.

---

## Modelos generativos

Hasta entonces, las IAs se usaban para dos cosas:

- **Clasificación de datos**: por ejemplo, identificar si una imagen contiene un gato o un perro.
- **Predicción de datos**: por ejemplo, predecir el siguiente valor en una serie temporal.

Y OJO... las IAs (modelos) hacen esto ¡INCREÍBLEMENTE BIEN! De hecho, llevamos muchos años disfrutándolo:

- La gestión de la carpeta de SPAM de mi email.
- Leer mi matrícula cuando entro al parking.

Pero es un uso que NO NOS SORPRENDIÓ: antes ya usábamos programas (basados en sistemas expertos) para tareas similares, aunque con menos flexibilidad y capacidad de adaptación. Las redes neuronales lo hacen mejor... pero fue una mejora con respecto a cosas que ya se hacían hace 30-50 años.

```text
Antes:
    DATOS -> MODELO -> RESULTADO (CLASIFICACIÓN O PREDICCIÓN)
    texto
    foto
    audio
    ...

Ahora:
    DATOS -> MODELO GENERATIVO -> RESULTADO (GENERACIÓN DE NUEVOS DATOS)
    texto                         textos
    foto                          fotos     que antes no existían... y que creíamos
    audio                         audios    que solo un humano era capaz de generar.
    vídeo                         vídeos
    ...
```

Esto nos rompió las ideas que teníamos en la cabeza... No podíamos imaginar que un programa fuera capaz de generar datos nuevos, originales, que antes solo un humano podía crear.

---

## Modelos

Son realmente a lo que llamamos IAs a día de hoy.
Y tenemos modelos básicamente de tres tipos:

| Tipo de modelo | Qué hace | Ejemplo | Comportamiento |
|---|---|---|---|
| De clasificación | Asigna una etiqueta a una entrada. | ¿Este email es SPAM? | DETERMINISTA |
| De predicción | Predice un valor continuo a partir de una entrada. | ¿Cuánto cuesta este coche? | DETERMINISTA |
| Generativo | Crea nuevos datos a partir de patrones aprendidos en los datos de entrenamiento. | Redáctame la respuesta a este cliente. | **NO DETERMINISTA** |

(Lo de NO DETERMINISTA tiene miga: ver el [spoiler](#spoiler-las-ias-no-son-deterministas) del final.)

### Fabricantes de modelos

Hay muchas empresas que se dedican a crear modelos:

- **OpenAI**: GPT
  - GPT Astra
    - Sol
    - Luna
    - Terra
- **Google**: Gemini
  - Gemini Pro
  - Gemini Lite
  - Gemini Flash
  - Neon, Argon
- **Meta**: LLaMA
- **Anthropic**: Claude, Fable, Mythos

  | Modelo | Tamaño | Parámetros |
  |---|---|---|
  | Claude Opus 5.5 | Muy grande | MUCHOS |
  | Claude Sonnet 5.5 | Mediano | MENOS |
  | Claude Haiku 5.5 | Pequeño | MUCHOS MENOS |

- **X**: Grok
- **Chinos**:
  - Qwen
  - DeepSeek

Algunos dan los modelos gratis. Otros los cobran.

### El tamaño: los parámetros

Estos modelos son redes neuronales.
Una de las formas de clasificarlos es por su tamaño, que se mide en **número de parámetros**. Ese número tiene relación directa con el número de conexiones sinápticas de la red neuronal: las redes neuronales tienen neuronas (en el mundo informático las llamamos perceptrones) y los parámetros tienen que ver con las conexiones entre ellas.

Hoy en día tenemos modelos de entre 1 y 700 billones de parámetros. Es mentira... son billones de los americanos, que son muy exagerados. Para nosotros son MILLARDOS (miles de millones):

```text
50.000.000.000 (50 mil millones) = 50B   ("50 billion")
```

Un parámetro es un número decimal, que en un soporte informático se codifica con 4 bytes.

```text
50 kM de parámetros × 4 bytes = 200 kM de bytes = 200 GB
```

¿En la RAM de qué portátil pongo eso?

### El hardware: CPU frente a GPU

Estos programas hacen tantas operaciones que una CPU no sirve: las CPUs son muy lentas para la cantidad de operaciones que estos modelos requieren.
Por eso se utilizan GPUs o TPUs (unidades de procesamiento gráfico o unidades de procesamiento tensorial), que están diseñadas para realizar muchas operaciones en paralelo de manera eficiente.

| | CPU | GPU |
|---|---|---|
| Operaciones en paralelo | Pocas | Muchísimas |
| Precisión | Mucha | Menor |
| Cores | Una muy gorda: 96 | 4k-10k |
| Memoria | RAM | La suya propia: **VRAM** |

Un ejemplo de por qué a veces la precisión da igual: una pantalla 4K son 3840×2160 píxeles (más de 8 millones). Para decidir si pongo un píxel en verde o en rojo, con que me dé un número sin decimales me vale el resultado.
Para el dinero que hay en una cuenta bancaria no vale... ahí necesitamos precisión absoluta.

Eso sí, habitualmente las GPUs no usan la RAM.
La RAM es la memoria con la que alimento a la CPU; la GPU tiene la suya propia: la **VRAM**.

Como la RAM está tan cara, se están creando sistemas híbridos donde GPU y CPU comparten la memoria: usan la VRAM de la GPU y la RAM del sistema de forma conjunta para manejar grandes volúmenes de datos sin depender únicamente de una de las dos.

Pero aun así... ¿¿una GPU con 200 GB de RAM??
Una gráfica buena, hace 2 años, eran 1.500-2.000 €.

### Entrenar un modelo es carísimo

OpenAI crea los modelos GPT y herramientas como ChatGPT o Codex.
Crea modelos, los entrena y luego los prueba, antes de comercializarlos.

Entrenar un modelo (que es crearlo) es CARÍSIMO.

- La última versión de la que dieron datos fue GPT-3.5 (de hace ya 3 o 4 años). Costó entrenarla **100 M$ y 3 meses**... y 6,4 millones de horas de cómputo:

```text
6,4 M horas = 6.400.000 / 24 = 266.666,67 días ≈ 730 años ≈ 7 siglos
```

¿Dónde está el truco? Son horas de GPU... pero pongo un HUEVÓN DE GPUs en paralelo. ¡MILES!

```text
3 meses ≈ 90 días × 24 h = 2.160 horas
6.400.000 horas de GPU / 2.160 horas ≈ 3.000 GPUs trabajando a la vez
```

### Ejecutarlo también es carísimo

Eso es entrenarlo. Otra cosa es EJECUTARLO YA ENTRENADO...
Un modelo con 100 kM de parámetros requiere, al menos, que eche 100 kM de operaciones para generar una salida.

La ejecución también es CARÍSIMA:

- Electricidad.
- Tener el hardware adecuado para ejecutar el modelo, como GPUs potentes y suficiente memoria.

---

## Elegir bien el modelo

Necesito elegir bien el modelo que quiero usar.
¿Por qué? Por dos motivos:

- Costes.
- Tiempo.

| | Modelo grande | Modelo pequeño |
|---|---|---|
| Coste | Mucho dinero | Menos dinero |
| Tiempo de respuesta | Tarda mucho | Tarda menos |
| Para qué | Problemas complejos | Problemas sencillos |

Dependiendo de lo complejo que sea el problema que quiera resolver, elegiré un modelo más grande o más pequeño.
Cada tarea requerirá un modelo adecuado en tamaño y capacidad para resolverse de manera eficiente.

Un programa, cuando lo monto, no hace uso de un modelo... Hace uso de **decenas de modelos enganchados entre sí**.

### De qué va (y de qué no va) el curso

**Y AQUÍ VOY A HACER UNA PARADA:**

- Una cosa es usar ChatGPT, Claude Code, Gemini o Copilot para ayudarme con mis tareas diarias. **DE ESTO NO VA EL CURSO**, aunque hablaremos de ello.
- Otra cosa es construir programas que integren múltiples modelos de IA dentro de un negocio. **DE ESTO VA EL CURSO.**

### No todo son LLMs

Se han puesto muy de moda los LLM (*Large Language Models*), que son modelos de lenguaje de gran tamaño capaces de generar texto de manera autónoma y realizar tareas complejas de procesamiento del lenguaje natural.

- Les paso un texto y generan un texto. Por ejemplo, Claude o GPT.

Pero hay muchos otros tipos de modelos:

- NanoBanana: de texto a imagen.

Un programa que traduzca en tiempo real necesita tres modelos encadenados:

```mermaid
flowchart LR
    A(["Audio<br/>(idioma origen)"]) --> M1["Modelo 1<br/>transcribe"]
    M1 --> T1(["Texto<br/>(idioma origen)"])
    T1 --> M2["Modelo 2<br/>traduce"]
    M2 --> T2(["Texto<br/>(idioma destino)"])
    T2 --> M3["Modelo 3<br/>genera la voz"]
    M3 --> B(["Audio<br/>(idioma destino)"])
```

---

## Ejemplo: un sistema de reclamaciones

> Imaginad un sistema de reclamaciones que monto para una empresa de TELEFONÍA.

Los usuarios mandan reclamaciones vía:

- Chat.
- WhatsApp.
- Formulario en la web.
- Llamando a un teléfono.

Y luego, una vez capturo que han reclamado, se inicia un proceso (de negocio) para el trámite de la reclamación.

- ¿Qué cosas habrá que hacer?
  - Triaje de la reclamación (determinar su prioridad y categoría).
  - Enrutamiento de la reclamación al departamento correspondiente.
  - Extraer información relevante de la reclamación (datos del cliente, detalles del problema, fechas, etc.).

Este sistema lo hemos montado desde hace DÉCADAS.
¿Podemos ayudarnos de una IA en este sistema? ¿O de muchas IAs?
¿Para qué? Y no hablo de para construirlo.

### 1. La entrada: dejarlo todo en texto

| Canal | Qué llega | Qué hago | Tipo de IA |
|---|---|---|---|
| WhatsApp | AUDIO | Transcribirlo a TEXTO | IA GENERATIVA |
| WhatsApp | TEXTO | Nada: ya es TEXTO | — |
| Formulario | TEXTO | Nada: ya es TEXTO | — |

Si me comunican por audio, respondo por audio (necesito *hablar* la respuesta textual) → IA GENERATIVA.

### 2. Triaje y enrutamiento

**Categorizarlo** → IA

- Facturación.
- Incidencia de servicio.
- ????

**Enrutarlo** (departamento, persona...) → IA de CLASIFICACIÓN

PERO HAY OTRO TEMA: ¿¿el IDIOMA??

- Traducirlo → IA GENERATIVA.
- Mandarlo a una persona que hable el idioma del cliente → IA de CLASIFICACIÓN.

### 3. Sacarle el jugo a la reclamación

Un EMAIL de ejemplo:

```text
Hola cabrones!!!
Me habéis cobrado por cuarta vez el puto extra de las narices del producto no se que
que ya lo di de baja hace 3 meses.
Me tenéis hasta las narices.
DEVOLVERME LA PASTA MALDITOS BASTARDOS
Adjunto: PDF
```

| Qué saco | De dónde | Tipo de IA |
|---|---|---|
| Análisis de sentimiento: el nivel de encabronamiento de la persona | Del email | IA de CLASIFICACIÓN |
| Nombre del cliente, detalle de los cobros, fecha | Del PDF | IA PREDICTIVA |
| Motivo de la reclamación: cobro reiterado de un producto que no está contratado (se dio de baja hace 3 meses) | Del email | IA GENERATIVA |

### 4. La respuesta

Quiero generar una respuesta en base al tono, empatizando, en base al problema, con la solución... → IA GENERATIVA.

### Todo junto

```mermaid
flowchart TD
    C["Canales:<br/>chat, WhatsApp, formulario, teléfono"] --> AU{"¿Llega en audio?"}
    AU -- "Sí" --> TR["Transcribir a texto<br/>IA GENERATIVA"]
    AU -- "No" --> TX(["TEXTO"])
    TR --> TX
    TX --> ID["Idioma: traducirlo (GENERATIVA)<br/>o mandarlo a quien lo hable (CLASIFICACIÓN)"]
    ID --> CAT["Categorizar<br/>IA de CLASIFICACIÓN"]
    ID --> SEN["Análisis de sentimiento<br/>IA de CLASIFICACIÓN"]
    ID --> EXT["Extraer datos del PDF<br/>IA PREDICTIVA"]
    ID --> MOT["Motivo de la reclamación<br/>IA GENERATIVA"]
    CAT --> ENR["Enrutar: departamento, persona...<br/>IA de CLASIFICACIÓN"]
    SEN --> RES
    EXT --> RES
    MOT --> RES
    ENR --> RES["Generar la respuesta<br/>IA GENERATIVA"]
    RES --> VOZ["Si vino por audio: locutarla<br/>IA GENERATIVA"]
```

### ¿Y esto qué le aporta a la empresa?

¿Qué tal le iría a mi empresa si pudiera automatizar TODOS ESOS TRABAJOS? ¿Le ayudaría? MOGOLLÓN. ¿En qué?

- Motivación del personal.
- Ahorro de horas de trabajo: puedo liberar a la persona el 50 % de su tiempo productivo.
  - Si a la persona le pago 1.500 €/mes y le libero la mitad de las horas, me puedo permitir pagar por esto al menos 750 €/mes.
  - Realmente esto le saldría a la empresa por 150-200 €/mes.
- Tiempos de respuesta más rápidos.
- Reducción de errores humanos.

CADA TAREA que quiera automatizar necesitará al menos una IA.
¿Necesito implementar todo eso de golpe? NO... puedo ir poco a poco. Y será lo normal.

> **Este es el punto:** en casi todo sistema puedo automatizar un huevo de pasos. Esto es lo que queremos.

---

## Qué necesito, y qué me da AWS

Eso sí, para automatizar con IA esos trabajos necesito:

| Qué necesito | Quién lo pone |
|---|---|
| Modelos de IA. ¿Cuántos? ¡UN HUEVÓN! | AWS |
| Muchas decisiones, que así no tengo que tomar yo (*1) | AWS |
| Infraestructura donde correr esos modelos | AWS |
| Alguien que configure aquello y haga el desarrollo | **Esto es lo que vamos a aprender aquí** |

**(*1) Por ejemplo:** ¿qué modelo uso para extraer información de un PDF? ¡Y yo qué sé! Hay muchos.

Entonces Amazon me dice: si lo que quieres es simplemente leer datos de un PDF, dame el PDF, dime qué tipo de datos quieres sacar y yo me encargo de:

- Elegir el modelo por ti.
- Instalarlo en un servidor mío.
- Montar un microservicio REST que reciba peticiones y las pase al modelo, y que tome la respuesta del modelo y la convierta en JSON para mandártela a ti.
- Ponerte monitorización y alta disponibilidad.
- Cobrarte por uso.

Ellos eligen:

- El lenguaje de programación del microservicio.
- El API de ese microservicio.
- Las herramientas de monitorización.
- El modelo...
- Todo.

Y tardo 5 minutos... y no tengo mucho control... pero me fío de Amazon.

### Enlatado frente a artesanía

Este es uno de los servicios que me ofrecen... ¡MUY ENLATADO!
Hay otros servicios que veremos en el curso que son MENOS ENLATADOS:
más trabajo para ti, y menos pasta que pagas.

| | Lo hace AMAZON (enlatado) | Lo haces TÚ (artesanía) |
|---|---|---|
| Horas de desarrollo | Las pagas a Amazon | Las metes tú |
| Tiempo hasta tenerlo | Acabas antes | Tardas más |
| Garantía de que funciona | Sí | La que tú le des |
| Control y libertad | 0 | Todo (Y VIVES CON ELLO) |

TÚ DECIDES.

NORMALMENTE, cuando hacemos uso de un cloud para temas de IA, es para dejárselo todo al cloud. ARTESANÍA 0.
Si quiero artesanía, no me voy a un cloud. O me voy solo por la infra... pero en general no hay mucho término medio.

---

## El coste real: el TCO

Cuando nos dedicamos al desarrollo de software tenemos un problema: NUESTRA ESCASA VISIÓN. ¡ESTAMOS TUERTOS!
Me pierdo la mitad del recorrido.

Una cosa es el coste de desarrollo.
Las empresas miran el **TCO** (*Total Cost of Ownership*), que incluye no solo el coste de desarrollo, sino también el mantenimiento, la infraestructura, la operación, la resolución de incidencias, la formación y otros gastos asociados a lo largo del ciclo de vida del software.

El desarrollo de un producto es NADA comparado con su operación durante años 24x7.
¡AHÍ SE VA LA PASTA!

Y aun así, las cuentas del uso de la IA salen. Con una reclamación de unas 189 palabras:

```text
1 millón de palabras: ¡16 euros!

1.000.000 / 189 = 5.291 reclamaciones por 16 euros
Si proceso 200k reclamaciones/mes (¡¡¡QUÉ LOCURA!!!):
200.000 / 5.291 ≈ 40 millones de palabras
40 × 16 = 640 euros
```

---

## Modelos de proyecto

Según quién se quede con el desarrollo y quién con la operación, tengo:

- Un proyecto donde haces solo el desarrollo, y la operación es del cliente.
- O donde haces la operación.
- O donde ofreces el servicio completo.

Los dos casos típicos:

| | Desarrollo a medida | SaaS (*Software as a Service*) |
|---|---|---|
| Qué hago | Te hago un desarrollo a medida y te lo mantengo | Creo un software y te lo opero |
| La operación es... | ¡Tuya! | Mía |
| Qué me pagas | El desarrollo (y el mantenimiento) | Una cuota (fija, por uso...) |
| Quién paga el cloud | El cliente | Yo |

**Ejemplo 1 (a medida).** Monto a Telefónica un sistema para reclamaciones... y le entrego el sistema.
Telefónica contratará a Google, a AWS, a Azure... ni lo sé ni me importa.
Y ellos pagan a Google, AWS, Azure o a quien sea, que no me importa, en base a su uso.

**Ejemplo 2 (SaaS).** Monto un servicio para gestionar reclamaciones de medianas empresas.
Me pagan una cuota de 60 € al mes por el servicio.
Yo pago a AWS, a Azure... ya me lo miro: lo voy a pagar yo.

### Quién llama a estos servicios

¡Esos programas no los usan USUARIOS FINALES!
Estos programas se llaman desde programas que estamos corriendo en SERVIDORES.

```mermaid
sequenceDiagram
    actor U as Usuario (móvil / navegador)
    participant S as Servidor (de la empresa o mío)
    participant N as Microservicio en la nube (AWS / Azure / Google)
    U->>S: petición
    S->>N: llamada al servicio de IA
    N-->>S: respuesta (JSON)
    S-->>U: resultado
```

---

## Agente de IA

¿Te acuerdas de lo de aprender [por cabezonería](#los-humanos-también-aprendemos-así)? Aquí está.

Al modelo le damos la posibilidad de **escribir programas y ejecutarlos**.
Hoy en día, con un programa puedo hacer lo que quiera en el mundo FÍSICO:

- Puedo frenar un coche.
- Puedo controlar un avión.
- Puedo lanzar un misil.
- Puedo subir un ascensor.
- Abrir una puerta.
- Regar una cosecha.
- O abrir un embalse de una central hidroeléctrica.

---

## Spoiler: las IAs no son deterministas

¡¡¡SPOILER!!! Uno de los grandes problemas que tenemos hoy en día con las IAs (programas) es que **NO SON DETERMINISTAS**.

¿¿¿CÓMO???

Esto nos ha vuelto la cabeza loca... y nos la sigue volviendo.

Hasta ahora, cualquier programa que los humanos creábamos tenía un comportamiento determinista: dadas las mismas entradas, siempre producía las mismas salidas. ESTO ES CRÍTICO para poder confiar en los programas y predecir su comportamiento.

Pero los modelos generativos no funcionan así: pueden producir resultados diferentes incluso con las mismas entradas, lo que rompe con nuestra intuición y nos obliga a replantear cómo interactuamos con estos sistemas y cómo confiamos en ellos.

Y es porque por dentro usan NÚMEROS ALEATORIOS para generar los resultados, lo que introduce variabilidad y hace que el comportamiento del modelo no sea determinista. Son programas con comportamiento **ESTOCÁSTICO**.

| | Programa tradicional | Modelo generativo |
|---|---|---|
| Mismas entradas... | ...mismas salidas, SIEMPRE | ...salidas distintas cada vez |
| Comportamiento | Determinista | Estocástico (usa números aleatorios) |
| ¿Puedo predecir el resultado? | Sí | A priori, ni idea |

A priori no tengo ni idea del resultado que voy a obtener, incluso si conozco perfectamente la entrada. Esto es completamente diferente a los programas deterministas tradicionales y nos obliga a cambiar nuestra forma de pensar sobre la confiabilidad y la previsibilidad de los sistemas basados en IA.

---

## Ideas clave del día

- Una **IA** es un programa que simula cadenas de razonamiento humano. Hoy, IA = **Machine Learning**: programas (MODELOS) creados por otros programas a partir de DATOS.
- De todos los algoritmos, el que lo ha petado son las **redes neuronales**; y dentro de ellas, los **Transformers** (2017), que miran la secuencia entera a la vez en lugar de ir perdiendo memoria.
- Los modelos sirven para **clasificar**, **predecir** y —la sorpresa— **generar datos nuevos**.
- El tamaño de un modelo se mide en **parámetros** (miles de millones): 50 kM de parámetros son 200 GB de memoria... de **VRAM**, en GPUs.
- **Entrenar** un modelo es carísimo, y **ejecutarlo** también: por eso se elige el modelo más pequeño que resuelva la tarea (costes y tiempo).
- Un sistema real no usa un modelo: usa **muchos modelos enganchados**, uno (al menos) por tarea que quiero automatizar. Y se puede ir poco a poco.
- **AWS** pone los modelos, la infraestructura y un montón de decisiones ya tomadas. Cuanto más ENLATADO el servicio, menos trabajo y menos control.
- Lo que cuenta no es el coste de desarrollo, sino el **TCO**: la operación 24x7 durante años es donde se va la pasta.
- Estos servicios no los usan usuarios finales: se llaman **desde servidores**.
- Un **agente** es un modelo al que dejamos escribir y ejecutar programas... y los modelos generativos **no son deterministas**. Quédate con esa combinación.
