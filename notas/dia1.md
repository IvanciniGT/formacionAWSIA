
# AI: Inteligencia Artificial

Qué es una AI?

- Algoritmos que piensan por nosotros
- BBDD de experiencias
- Aprender sobre datos... aprende sobre lo que escribimos
- Aprendizaje y razonamiento
- Herramienta que tiene acceso a muchos datos y que puede dar soluciones mucho más rápida que otras
- Máquina que intenta simular la inteligencia humana

ESO SI LO TENEMOS CLARO: HA TRANSFORMADO LA FORMA EN LA QUE TRABAJAMOS HOY EN DIA... iría más.. EN LA QUE VIVIMOS EL DIA A DIA.. y la forma en la que PENSAMOS!

---

Máquina que intenta simular la inteligencia humana. La máquina es la COMPUTADORA... que llevamos con ella más de un siglo.
Las IAs tienen que ver más con PROGRAMAS (herramienta) que corren sobre la computadora.

Las IAs son programas que corren sobre computadoras, intentando simular cadenas de razonamiento humano.
Lo que buscamos es programas que sean capaces de hacer de forma AUTONOMA trabajos que antes hacían los humanos.. pero trabajos que requieren de razonamiento para la toma de decisiones.

A lo largo de los años (décadas) el concepto de IA ha ido evolucionando.
Antiguamente trabaábamos con lo que llamamos IA : Sistemas expertos.
Qué era eso? 
Los sistemas expertos eran programas diseñados para imitar la toma de decisiones de un experto humano en un dominio específico. Se basaban en reglas y hechos predefinidos, y podían resolver problemas bien estructurados, pero tenían dificultades para manejar situaciones nuevas o inciertas.

Básicamente hablamos de programas llenos de IFs (condicionales) que seguían reglas predefinidas para tomar decisiones.

Esto tenía limitaciones importantes: 
- Estábamos condicionados por las reglas predefinidaspor el equipo de expertos con los que diseñaban el sistema.
- No podían aprender de nuevas experiencias y por ende su conocimiento quedaba limitado a lo que se había programado inicialmente.
- No se adaptaban bien a cambios en el entorno o a situaciones nuevas que no estuvieran contempladas en sus reglas predefinidas.

En un momento da, aparece una nueva disciplina, en el mundo de las ciencias de la computación y la inteligencia artificial: el aprendizaje automático (Machine Learning).

# Machine learning... (un poquito más de mediados del sigo pasado)

Son técnicas con las cuales buscamos crear programas, que son desarrollados íntegramente por otros programas.
Los humanos nos quitamos del medio... en lo referene a la programación.
Los humanos nos limitamos a decirle al programa que va a programar el programa que va a hacer tareas simulando razonamientos humanos qué tipo de algoritmo debe usar para crearlo.. y algunos parámetros adicionales que queremos que tenga en cuenta.

Hoy en día, cuando hablamos de IA, nos referimos a Machine Learning.
Y ya no hay expertos codificando reglas explícitas. Ahora los programas aprenden solos a partir de los datos que se les proporcionan.

Los humanos también aprendemos de datos... es una de las formas en las que los humanos aprendemos... no la única.
    --> Machine Learning (aprendemos de los datos) ^^^^
Otra es por cabezonería (intentamos hacer las cosas de una forma.. y si no salen, las intentamos hacer de otra...hasta que loo conseguimos.)

        - Si un niñó me dicen que pesa 3kg, qué edad tiene? Estimación?
          - Menos de 1 año
          - Entono a 1 mes
          - Recien nacido
        - Un coche familiar nuevo de unos 120cv... de gasolina... De gama media, cuánta pasta cuesta?
          - ~30k
          - ~35k

    --> Hoy en día estamos aquí ^^^^ Es lo que permiten los AGENTES de IA.

    DATOS                    \
    Programa (programador)   / IA (otro programa creado por el programa "programador") que aprende de los 
                                datos para ser muy eficiente en la tarea que se le asigna.
                                Tarea que requiere de razonamiento y toma de decisiones, similar a lo que haría un humano experto en ese dominio.

# Los algoritmos de Machine Learning con los que se escriben estos programas (llamados IAs por la gente que no está metida en el mundillo. Dentro del mundillo a estos programas se le llama MODELOS)

Hay muchos de estos algoritmos:
- Regresión lineal
- Árboles de decisión
- Máquinas de soporte vectorial (SVM)
- K-vecinos más cercanos (KNN)
- Redes neuronales   <--- ESTO ES LO QUE LO HA PETADO!
Los otros algoritmos (hay más de cien) no lo hacían mal... Pero las redes neuronales han revolucionado el campo por su capacidad de aprender representaciones complejas de los datos y de generalizar mejor en tareas difíciles.

## Deep Learning

El Deep Learning es una subárea del Machine Learning que se centra en el uso de redes neuronales profundas, es decir, redes neuronales muy complejas.
Dentro de este mundillo del DeepLearning hubo un punto de inflexión: 2017.
Google lanza un artículo: "Attention is All You Need", que introduce una arquitectura para el diseño de redes neuronales basada en el mecanismo de atención, conocida como Transformer. 
Esto cambia todo.

Y es curioso... porque los humanos (ningún humano) sabe a día de hoy bien como funciona internamente un Transformer. Ni por qué funciona tan bien en tantas tareas diferentes.
PERO FUNCIONAN increíblemente bien en una amplia variedad de tareas, desde traducción automática hasta generación de texto y reconocimiento de imágenes.

Googl, basado en esa arquitectura crea un primer modelo: BERT (Bidirectional Encoder Representations from Transformers), es el que usa su TRADUCTOR.
Hasta entonces había grandes problemas en las formas en las que la redes neuronales trabajaban:
1. Cuando procesaban un elemento de información, solo tenían en cuenta los elementos que habían procesado hasta ese momento. Se perdían mucho.
> Es como si intento entender una fotografía mirando un punto de la fotografía y los "pixels" anteriores a ese

    XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
    XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
    XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
    XXXXXXXXXXXXXXXXO...............
    ................................
    ................................
    ................................
    ................................
    ................................

2. Iban perdiendo mucha memoria
   Volviendo al ejemplo de la foto y los pixels...
   Iban pixel a pixel... 
   - Cuando estaban con el pixel 2, tenian en cuenta el pixel 1, además del 2.
     Y eso daba un resultado (una interpretación).
   - Cuando estaban con el pixel 3, no tenían en cuenta el pixel 1 y 2.. solo la interpretación del pixel 1 y 2
   - Cuando iban con el pixel 400, tenían en cuenta solo la interpretación de los pixels anteriores, pero no los pixels individuales.
     Para este monmento... el modelo ya sa había olvidado de lo que había en los primeros pixels... solo le quedaba un recuerdo de ellos.

Esta forma de trabajo es la que cambia el modelo transformador... Analiza la foto, un texto, un audio o cualquier secuencia de datos en su totalidad, prestando atención a todas las partes relevantes al mismo tiempo, sin perder información importante de los elementos anteriores.

Todas las redes neuronales de hoy en día (90% de ellas) utilizan algún tipo de mecanismo de atención inspirado en los Transformers, ya que permite manejar secuencias largas de datos sin perder información importante y con una capacidad de generalización mucho mayor que los modelos anteriores.

Esto fué un hito... pero hubo otro: CHATGPT.
Pero no tanto chatgpt, como otra cosa.... que había dentro de chatgpt. Y que ni siquiera la habían pensado/creado los de OpenAI:
EL USAR este tipo de programas para un uso que hasta entonces no habíamos imaginado: GENERAR DATOS NUEVOS.

# Modelos generativos

Hasta entonces, las IAs se usában para 2 cosas:
- Clasificación de datos (por ejemplo, identificar si una imagen contiene un gato o un perro)
- Predicción de datos (por ejemplo, predecir el siguiente valor en una serie temporal)
Y OJO... las IAs(modelos) hacen esto INCREIBLEMENTE BIEN! Y de hecho llevamos muchos años disfrutando esto.
Pero es un uso que no sorprendía tanto (antes ya hacíamos esto pero con sistemas expertos)... Las IAs (modelos-Redes neuronales) lo hacen mejor que lo que se hacía antes.. pero no fue un uso que nos sorprendiera.
Ejemplos:
- La gestión de la carpeta SPAN de mi email.
- Leer mi matricula cuando entro al parking.

Estos usos de las IAs han estado con nosotros por años... y de hecho , antes ya usábamos programas (basados en sistemas expertos) para tareas similares, aunque con menos flexibilidad y capacidad de adaptación. Ahora funcionan mejor... pero NO NOS SORPRENDÓ... Fue una mejora con respectoa cosas que ya se hacían hace 30-50 años.

    Antes:
        DATOS -> MODELO -> RESULTADO (CLASIFICACIÓN O PREDICCIÓN)
        texto
        foto
        audio
        ...

    Ahora:
        DATOS -> MODELO GENERATIVO -> RESULTADO (GENERACIÓN DE NUEVOS DATOS)
        texto                         textos
        foto                          fotos     que antes no existían... Y que creíamos que solo un humano era capaz de generarlas.
        audio                         audios
        video                         videos
        ...

Esto nos rompió las ideas que teníamos en la cabeza... No podíamos imaginar que un programa fuera capaz de generar datos nuevos, originales, que antes solo un humano podía crear.

# Modelos

Son realmente a lo que llamamos IAs a día de hoy.
Y tenemos modelos básicamente de 3 tipos:
- Modelos de clasificación: asignan una etiqueta a una entrada.                                          \ DETERMINISTAS
- Modelos de predicción: predicen un valor continuo a partir de una entrada.                             / 
- Modelos generativos: crean nuevos datos a partir de patrones aprendidos en los datos de entrenamiento  > NO DETERMINISTAS

Hay muchas empresas que se dedican a crear modelos.

Estos modelos son redes nauronales...
Una de las formas de clasficicarlos es en base a su tamaño. Se miden en número de parámetros. Ese número tiene relación directa con el número de conexiones sinápticas en la red neuronal. Las redes neuronales tienen neuronas (en el mundo informático las llamamos perceptrones) y los parámetros tienen que ver con las conexiones entre ellas.

Hoy en día tenemos modelos de entre 1 y 700 billones de parámetros. Es mentira... son billones de los americanos.. que son mu exageraos.Para nosotros son MILLARDOS (mil millones):

    50.000.000.000 (50 mil millones) 50b

Un aprametros es un número decimal.. que en un soporte informático se codigoca con 4 bytes.
50kM * 4 bytes = 200kM bytes = 200 GB

En que RAM de que portatil pongo eso?
Estos programas hacen tantas operaciones que una CPU no sirve. Las CPUs son muy lentas haciendo operaciones para la cantidad de operaciones que estos modelos requieren. 
Por eso se utilizan GPUs o TPUs (Unidades de Procesamiento Gráfico o Unidades de Procesamiento Tensor), que están diseñadas para realizar muchas operaciones en paralelo de manera eficiente.
CPU permite hacer pocas operaciones en paralelo con mucha precisión.
GPU permite hacer muchas operaciones en paralelo, pero con menor precisión que una CPU.
    4k : 4096x2160 si pongo un pixel en verde o rojo
        Es que con que me de un numero sin decimales me vale el resultado
Para el dinero que hay en una cuenta bancaria no vale... necesitamos precisión absoluta.

Una CPU muy gorda son 96 cores.
Un GPU son 4k-10k cores.
Eso si.. habitualmente no usan la RAM.
La RAM es la memoria con que alimento a la CPU.
La GPU tiene su ram: VRAM.

Como la RAM está tan cara, hay sistemas híbridos que esán creando donde GPU/CPU comparten la memoria de manera más eficiente, utilizando la VRAM de la GPU y la RAM del sistema de forma conjunta para manejar grandes volúmenes de datos sin depender únicamente de la costosa RAM del sistema.

Pero aún así.. una GPU con 200Gbs de RAM??? 
Una gráfica buena, hace 2 años eran 1500€-2000€

OPENAI ... crea los modelos GPT... y herramientas como CHAT-GPT o CODEX.
Crea modelos... los entrena.. y luego los prueba... antes de comercializarlos.

Entrenar un modelo (que es crearlo) es CARISIMO.
- Última version publicada y de la que dieron datos de GPT-3.5 (de hace ya 3 o 4 años). Costo entrenarla 100M$. 3 meses.

Fabricantes de modelos:
- OpenAI    GPT

        GPT Astra
            Sol
            Luna
            Terra

- Google    Gemini
         GEMINI - PRO
         GEMINI - LITE
         GEMINI - FLASH 

        NEON, ARGON

- Meta      LLaMA
- Anthropic Claude, Fable, Mythos

        Claude Opus 5.5         Muy grande  MUCHOS PARAMETROS
        Claude Sonnet 5.5       Mediano     MENOS PARAMETROS
        Claude Haiku 5.5        Pequeño     MUCHOS MENOS PARAMETROS

- X         Grok
- Chinos:
  - Qwen
  - DeepSeek

6.4M horas = 6400000 / 24 = 266666.67 días = 730.14 años = 7 siglos. Donde está el truco..
Horas de GPU.. pero pongo un HUEVON DE GPUS en paralelo.. MILES!
Y tardo 2 meses.

Eso entrenarlo.. Otra cosa es el EJECUTARLO YA ENTRENADO...
Que un modelo con 100kM de parametros, al menos requiere que eche 100kM de operaciones para generar una salida.
La ejecución también es CARISIMA:
- Electricidad
- Tener el hardware adecuado para ejecutar el modelo, como GPUs potentes y suficiente memoria.

Algunos dan los modelos gratis. Otros los cobran.

---

Necesito elegir bien el modelo que quiero usar... 
Por qué? 2 motivos:
- Costes
- Tiempo

Un modelo muy grande, cuesta mucho dinero y tarda mucho en dar una respuesta.
Un modelo más pequeño, cuesta menos dinero y tarda menos en dar una respuesta.

Dependiendo lo complejo del problema que quiera resolver, elegiré un modelo más grande o más pequeño.
Cada tarea requerirá un modelo adecuado en tamaño y capacidad para ser resuelta de manera eficiente.

Un programa, cuando lo monto no hace uso de un modelo... Hace uso de decenas de modelos enganchados entre si.

Y AQUI VOY A HACER UNA PARADA:
- Una cosa es usar chatpgt, claud code, gemini, copilot, para ayudarme con mis tareas diarias. DE ESTO NO VA EL CURSO, aunque hablaremos de ello.
  ---
- Otra cosa es construir programas que integren múltiples modelos de IA dentro de un negocio (DE ESTO VA EL CURSO)

Se han puesto muy de moda los LLM (Large Language Models), que son modelos de lenguaje de gran tamaño capaces de generar texto de manera autónoma y realizar tareas complejas de procesamiento del lenguaje natural.

    - Les paso un texto y generan un texto. Por ejemplo CLAUDE, GPT.

Pero hay muchos otros tipos de modelos:
- NanoBanana: De texto a Imagen

Un programa que traduzca en tiempo real:
- Un modelo que toma el audio y lo transcribe
- Otro modelo que traduce el texto transcrito a otro idioma
- Otro modelo que genera la voz en el idioma de destino 

---
> Imaginad un sistema de reclamaciones que monto para una empresa: TELEFONIA

Los usuarios mandan reclamaciones via:
- Chat
- Whatsapp
- Formulario en la WEB
- Llamando a un teléfono 

Y luego, una vez capturo que han reclamado,se inicia un proceso (de negocio) para el trámite de la reclamación.
- Que cosas habrá que hacer?
  - Triaje de la reclamación (determinar su prioridad y categoría)
  - Enrutamiento de la reclamación al departamento correspondiente
  - Extraer información relevante de la reclamación (como datos del cliente, detalles del problema, fechas, etc.)

Este sistema le hemos montado desde hace DECADAS.
Podemos ayudarnos de una IA en este sistema? o de muchas IAs?
Para qué? Y no hablo de para construirlo.
- Whatsapp: AUDIO -> IA Transcribirlo ---> TEXTO  IA GENERATIVA
- Whatsapp: TEXTO ->                       TEXTO
- Formulario:  TEXTO ->                    TEXTO

Si comunican por audio, respondo por audio (necesito hablar la respuesta textual) -> IA GENERATIVA

Categorizarlo: IA
- Facturación
- Incidencia de servicio
- ????

Enrutarlo: Dpto... persona... IA CLASIFICACION
PERO HAY OTRO TEMA: IDIOMA???? -> Traducirlo IA GENERATIVA
                               -> Mandarlo a una persona que hable el idioma del cliente IA CLASIFICACION

EMAIL:
    Hola cabrones!!!
    Me habéis cobrado por cuarta vez el puto extra de las narices del producto no se que que que ya lo di de baja hace 3 meses.
    Me tenes hasta las narices.
    DEVOLVERME LA PASTA MALDITOS BASTARDOS
    Adjunto: PDF

    Analisis de sentimiento -> Nivel de encabronamiento de la persona -> IA CLASIFICACION
    En el PDF vendrá: Nombre del cliente, detale de los cobros, fecha -> IA PREDICTIVA
    En el email que viene: MOTIVO DE LA RECLAMACION: 
        Cobro reiterado de un producto que no está contratado (se dió de baja hace 3 meses) -> IA GENERATIVA

Quiero generar una respuesta, en base al tono, empatizando, en base al problema, con la solución... IA GENERATIVA

Que tal le iría a mi empresa si puedo automatizar TODOS ESOS TRABAJOS? Le ayudaría? MOGOLLON. En qué?
- Motivación del personal
- Ahorro de horas de trabajo    -> Puedo liberar a la persona en 50% de su tiempo productivo.
    - Si a la persona le pago 1500€ mes... y le liobero la mitad de las horas.. Me puedo permitir al menos pagar por esto: 750€/mes
      - Realmente le saldría esto a la empresa por 150/mes-200/mes
- Tiempos de respuesta más rápidos
- Reducción de errores humanos

CADA TAREA que quiera automatizar necesitará al menos una IA.
Necesito implementar todo eso de golpe? NO... puedo ir poco a poco. Y será lo normal.

Este es el punto. En casi todo sistema puedo autoamtizar un huevo de pasos. Esto es lo que queremos.
Eso si.. para automatizar con IA esos trabajos necesito:
- Modelos de IA.. Cuántos? HUEVON!                          \
- Muchas decisiones que así no tengo que tomar yo *1           > AWS
- Infraestructura donde correr esos modelos                 / 
- Alguien que configure aquello / haga el desarrollo.       > Y Esto lo que vamos a aprender aquí!



*1: Por ejemplo:
Qué modelo uso para extrar información de un PDF? Y yo que se! Hay muchos.
Entonces Amazon me dice.. :
Si lo que quieres es simplemente leer datos de un PDF, Dame el PDF, dime quñe tipo de datos quieres sacaar, y yo me encargo.
De :
- Elegir el modelo por ti
- Instalarlo en un servidor mio
- Montar un microserviocio REST que reciba peticiones y las pase al modelo, y que tome la respuesta del modelo y la convierta en json para mandartela a ti.
- Te pongo monitorización, Alta disponibilidad,
- Te cobro por uso.
Eligen el lenguaje de programación del microservicio
El API de ese microservicio
Las herramienats de monitorización
El modelo,...
De todo
Y tardo 5 minutos.. y no tengo mucho control... pero .. Me fio de Amazon.

Luego este es uno de los servicios que me ofrecen... MUY ENLATADO!
Hay otros servicios que veremos en el curso, que son MENOS ENLATADOS...
Más trabajo para ti, y menos pasta que pagas.

O metes las horas en desarrollo o me las pagas a a m y acabas antes y te aseguras que funciona. TU DECIDES... Eso si, si lo hago yo (AMAZON) no tienes control (0), si lo haces tu tienes control, libertad (Y VIVES CON ELLO).

NORMALMENTE cuando hacemos uso de un cloud para temas de IA, es para dejarlo todo al cloud. ARTESANIA 0.
Si quiero artesaía, no me voy a un cloud. O me voy solo por la infra... pero en general no hay mucho término medio.

--

Cuando nos dedicamos al desarrollo de software tenemos un problema: NUESTRA ESCASA VISION. ESTAMOS TUERTOS!
Me pierdo la mitad del recorrido.

Una cosa es el coste de desarrollo.
Las empresas miran el TCO: Total Cost of Ownership, que incluye no solo el coste de desarrollo, sino también el mantenimiento, la infraestructura, operación, resolución de incidencias. la formación y otros gastos asociados a lo largo del ciclo de vida del software.

El desarrollo de un producto es NADA comparado con su operación durante años 24x7.
AHI SE VA LA PASTA!

1 Millón de palabras: 16 euros!

1000000 / 189 = 5291 reclamaciones por 16 euros.
Si proceso 200k reclamaciones/mes (QUE LOCURA!!!)
40 x 16 = 640 euros

PROYECTO donde haces solo desarrollo . Y la operación es del cliente
O donde haces la operación.
O donde ofreces el servicio completo.

---

Monto a Telefonica un sistema para reclamaciones... Y le entrego el sistema.
Telefonica contratará a Google, a AWS, A Azure.. ni lo se ni me importa.
Y ellos pagan a Google, AES, Azure o no lo se que no me importa en base a su uso.

--
Monto un servicio para gestionar reclamaciones a medianas empresas.
Me pagan una cuota de 60€ al mes por el servicio..
Yo pago a AWS a Azure.. ya me lo miro... lo voy a pagar yo.


...
Esos programas no los usas USUARIOS FINALES!
Estos programas se llaman desde programas que estamos corriendo en SERVIDORES!

    usuario (movil/navegador PC) -> Servidor de la empresa o mio -> Microservicio en la nube (AWS/Azure/Google)
                                 <-                              <-  


SaaS -Software as a Service- Yo creo un software y te lo opero. Tu me pagas un cuota (fija,... por uso)
Te hago un desarrollo a madida y te lo mantengo.. y la operación es tuya!

--

AGENTE IA

Al modelo, le damos la posibilidad de escribir programas y ejecutarlos.
Hoy en día con un programa puedo hacer lo que quier en el mundo FISICO.
- Puedo frenar un coche
- Puedo controlar un avión
- Puedo lanzar un misil
- Puedo subir un ascensor
- Abrir una puerta
- Regar una cosecha 
- O abrir un embalse de una central hidroeléctrica


---
SPOILER!!! Uno de los grandes progrmas que tenemos hoy en día con las IAs (programas) es que NO SON DETERMINISTAS!
COMO???!?!?!?
Esto nos ha vuelto la cabeza loca... y nos la sigue volviendo.
Hasta ahora, cualquier programa que los humanos creábamos tenía un comportamiento determinista: dadas las mismas entradas, siempre producía las mismas salidas. ESTO ESA CRÍTICO para poder confiar en los programas y predecir su comportamiento.
Pero los modelos generativos no funcionan así... pueden producir resultados diferentes incluso con las mismas entradas, lo que rompe con nuestra intuición y nos obliga a replantear cómo interactuamos y confiamos en estos sistemas.
Y es por que por dentro, usn NÚMEROS ALEATORIOS para generar los resultados, lo que introduce variabilidad y hace que el comportamiento del modelo no sea determinista. Son programas con comportamiento ESTOCASTICO.
A priori no tengo npi dl resultado que voy a obtener, incluso si conozco perfectamente la entrada. Esto es completamente diferente a los programas deterministas tradicionales y nos obliga a cambiar nuestra forma de pensar sobre la confiabilidad y la previsibilidad de los sistemas basados en IA.
