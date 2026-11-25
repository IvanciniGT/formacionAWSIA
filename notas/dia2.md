
# IA?

Programa que nos ayuda a automatizar una tarea/trabajo y que para ello requiere de aplicar cierto nivel de razonamiento o inteligencia.

Hoy en día las IAs son modelos de Machine Learning. Principalmente redes neuronales.

    IA = red nauronal = MODELO

Hay muchos fabricantes de modelos.. que generan familias de modelos... De cada famila generan varios (con más o menos neuronas y conexiones sinápticas = PARAMETROS - [1-Cientos] de miles de millones = millardos = BILLONES CUTRES de esos de los americanos):
- OPENAI: GPT
- ANTROPIC: Claude, Fable, Mythos
- Meta: LLaMA
- Google: Gemini, Veo(video), nanobanana(imágenes)
- X: Grok

Los modelos los clasificamos en primera instancia en base al tipo de tarea que nos permiten hacer:
- texto -> texto (LLM = Large Language Model)
- texto -> imagen (Text-to-Image)
- imagen -> imagen (Image-to-Image)
- imagen -> texto (Image-to-Text)
- audio -> texto (Speech-to-Text)
- texto -> audio (Text-to-Speech)
- texto -> video (Text-to-Video)

Hay modelos híbridos, que permiten desde un texto generar tanto imagen como otros textos.

Para que los usamos los modelos:
- Clasificar                            \
- Predecir                              / DETERMINISTAS
- Generar nuevos contenidos (datos)     > NO DETERMINISTAS (hay que lidiar con ello!)

En la empresa uso IAs (modelos) para varias cosas:
- Uso personal
  - Ayudarnos a escribir código (y arreglar código.. y resolver algunas dudas)
  - Generar documentación
- Automatizar tareas en procesos de negocio, normalmente regidos por un sistema / app                       <<<< AQUI ES DONDE COSAS COMO AWS, AZURE y otros aportan mucho valor
  - Antiguamente estas automatizaciones (que llevamos haciéndolas décadas funcionaban en base a reglas y datos).
  - Hoy en día esas automatizaciones sean definidas usando modelos de IA.

---

Una cosa es una IA (un modelo) .. y otra cosa, hacer uso de eso integrado en un proyecto.
Y son ligas diferentes.
No es solo tener una IA... que las hay a patadas (+3M)... o que la IA sea gratuita o de pago... Eso es lo de menos!
Dónde está el problema? El problema es tener aquello integrado dentro de un entorno de producción:
- Infraestructura de TI robusta y escalable: Para las IAs CARISIMA: MUCHA RAM, TARJETAS GRAFICAS MUY CARAS
- Necesito un servicio (hoy en día HTTP REST) con el que hablar con el modelo y exponer esa comunicación a través de un protocolo agnóstico al lenguaje de programación, como es HTTP. ESTO HAY QUE DESARROLLARLO
- Mantenimiento:
  - de la infra (SO, Parches de seguridad, actualizaciones de hardware)
  - de los modelos (actualizaciones)
  - del servicio de comunicación con el modelo (API, endpoints, autenticación)
- Sistemas de monitorización:
  - del rendimiento de la infraestructura
  - del uso y rendimiento de los modelos
  - del servicio de comunicación con el modelo (API, endpoints, autenticación)
  - de los costes (sobre todo con modelos caros), de la infra...
- Y todos esos trabajos además los hacen personas! Que cobran.. tienen esa mala costumbre.
 
EL GRUESO DE LA PASTA ESTA AQUI!!!!

---

Nuestro objetivo, en concreto para este curso, es reemplazar programas tradicionales basados en reglas y datos por soluciones que integren modelos de IA en los procesos de negocio. O automatizar algunas tareas de esos sistemas que antes no podía ni plantear.

TENGO UN SISTEMA (o voy a monatr uno nuevo)... y controla trabajos/procesos de negocio...
Y muchas tareas de esos procesos de negocio pueden ser automatizadas.
Necesito identificarlas y ver como una IA puede ayudar a automatizarlas.

Una vez hecho eso, plantear un procedimiento de desarrollo/implantación de esta solución/cambio.

Y posteriormente ver qué herramientas y servicios necesito para implementar esa solución de manera eficiente y sostenible.


> Ejemplo: Nuestro sistema de gestión de reclamaciones de una empresa de telecomunicaciones.
> Esto está desarrollado en el lenguaje de programación que sea.
> De hecho lo normal es que hoy en día ese sistema, sean muchos SUBSISTEMAS INDEPENDIENTES, escritos en muchos lenguajes de programación diferentes!

App mobile iPhone   (swift)
App mobile Android  (Kotlin)
App web             (JavaScript/TypeScript -> Angular, React, Vue)
Backend             (Java, .NET)

Yo que sé.. habra muchas cosas.

Y lo primero identifo tareas a automatizar.
- Me suben una factura (app mobile iPhone o Android, app we, nos llega de un proceso batch en lote)
  - Alguien antes entraba a la factura a LEERLA y extraer datos de ella:
    - Número de factura
    - Fecha de emisión
    - Importe total
    - Cliente
    - Concepto o descripción de los servicios prestados

    Y me pregunto... esto puedo automatizarlo? El leer la factura y extraer los datos de interés.
    Esto es algo muy simple... no es un proceso mega complejo... Pero cuántas horas ahorra a la persona que hacia este trabajo? ENORME!

Antes:
1. Llegaba un correo con la factura adjunta.
2. Un humano entraba en la factura y sacaba datos... (Los leía y copiaba)
3. Y luego los escribía en un formulario de la app
4. Cuando mandaba el formulario, se hacían consultas a una BBDD con esos datos para extraer informaicón adicional...  lo que hiciera la app

Voy a plantear una solución basada en IA para automatizar esta tarea.
Cómo lo planteo?
1. Llega un correo
2. Se lo paso a la IA y que saque los datos de interés 
 {"nu_factura": "12345", "fecha_emision": "2024-06-10", "importe_total": 100.0, "cliente": "Cliente X", "concepto": "Servicio Y"}
3. Y que haga el qué con ellos?
   - Se los pongo al humano en el formulario
   - Los mando directos al programa que consulta en la BBDD con esos datos para extraer información adicional.... o lo que haga falta.

EN FASE 1:
    - La IA extrae los datos de interés de la factura.
    - Se los presenta al humano en el formulario para que los revise y confirme.
    - Y el humano confirma que los datos son correctos y: (LE QUITAMOS EL COPIA/PEGA)
    - los envía al sistema que realiza las consultas en la BBDD y cualquier otro procesamiento necesario.
    - NECESITO RECOPILAR los datos y los casos en los que nuestro modelo ha funcionado BIEN y recopilar los datos/casos en los que ha fallado, para poder mejorar continuamente el modelo / integración.

Y este proceso de FASE 1 será ITERATIVO. Iré mejorando módelo, las instrucciones que le doy al modelo, y la integración con el sistema según los resultados que vaya obteniendo y los errores que se detecten. Iré sacando versiones... de este programatita.

Y Seguiré así... hasta que el 97% (por decir algo) de las veces la IA extraiga correctamente los datos de interés y el humano no haga ni la hueva!

Nunca llegará al 100%. Un humano lo haría? NO.. los hamanos nos equivocamos: Nos despitamos, hemos dormido poco...
Habrá tareas más sencillas... y habrá tareas más complejas... Las más sencillas, tendremos (humanos e IAs) menos probabilidad de cometer errores. Las más complejas, necesitaremos más iteraciones y mejoras para alcanzar un NIVEL ACEPTABLE de precisión.
Por esto mismo en estos sistemas TRADICIONALES siempre hemos tenido vueltas atrás.

En ese escenario quitaré al humano y paso a FASE 2:

FASE 2:
    - La IA extrae los datos de interés de la factura.
    - La IA envía los datos directamente al sistema que realiza las consultas en la BBDD y cualquier otro procesamiento necesario, sin intervención humana.
    - Necesito seguir MONITORIZANDO todo esto...que vaya bien... a ver si un cambio de versión de un modelo, una actuyalñización del sistema... hace que de repente haya muchas vueltas atrás.. y estamos metiendo una ineficiencia grande en el proceso de negocio.

---

# Cómo funciona una red neuronal por dentro.

> En una empresa de seguros, cuando quiero contratar el seguro de un coche me piden algunos datos:
 - Edad
 - Años de experiencia
 - KMs que hago al año
 - Sexo
 - Modelo de coche
 - Cuántos partes he dado el año pasado

Para qué? Calcular el riesgo: PROBABILIDAD DE QUE LES VAYA A DAR UN PARTE.
Esos datos tienen una relación DIRECTA con esa probabilidad? NO LA HAY

    Más edad más probabilidad de parte o menos? 
    Más experiencia menos probabilidad de parte o más?
                                        a +edad +experiencia 
                                        a +edad +despistado

Esas variables de entrada (INPUTS/ARGUMENTOS) no guardan una relación directa con la probabildiad de dar un parte.
Lo que guarda relación directa con dar un parte son otros conceptos:
    - Experiencia                                                                       +experiencia        -probabilidad_parte 
    - Capacidades del conductor                                                         +capacidades        -probabilidad_parte
    - Nivel de agresividad al volante                                                   +agresividad        +probabilidad_parte 
    - Nivel de seguridad del vehículo (si tiene sistemas de conducción medio autónoma)  +nivel_seguridad    -probabilidad_parte
    - Nivel de exposición al peligro                                                    +exposicion         +probabilidad_parte

Mis inputs lo que guardan relación es con esos FACTORES / CONCEPTOS.
    +edad +experiencia
    +edad -capacidades
    -edad +agresividad (especialmente para HOMBRES-XY)... por un motivo: TESTOSTERONA!

    +kms  +experiencia
    +kms  +exposicion

    CAPA DE ENTRADA                CAPA OCULTA                                              CAPA DE SALIDA
    PARTIMOS                       FACTORES                                                 RESULTADO

    sexo   ----------------------- experiencia
    edad  /----------------------- agresividad                                              probabilidad de parte
    kms   \------------\           exposición
    modelo_coche        \          nivel_seguridad
    ...                  --------- capacidades

    100 variables                   15 factores


        Esos factores son nuestros PERCEPTRONES. Ofrecen una salida: [0,1]  [-1,1]

    Lo que hago son estimaciones... evidentemente no :
    - Todas las abuelitas de 70 años tienen un nivel de agresividad de 0
    - Ni todos los jóvenes varones  tienen un nivel de agresividad de 0.7

    Pero... la verdad... tampoco me importa mucho acertar en todos.
    A una empresa de seguros le importa mucho si acierta en Juan o en Pepita? NO
    Lo importante es controlar EN CUANTOS SE EQUIVOCA (TASA DE ERROR). 
    Si sé que me equivoco en el 20%, el coste de ese 20% lo repercute al resto.. y sigo ganando pasta.

        Que es un perceptron?
            Una función del código:
                function nivel_agresividad(edad, sexo (0 = mujeres, 1 = hombres), kms, modelo_coche, ...) -> nivel_agresividad
                    resultado_parcial =  0.7 * edad + 0.6 * sexo + 0 * kms + 1.1 * modelo_coche + bias
                    Esto es lo primero que se hace:
                    resultado de la función suele ser algo del tipo: 1/1-e^-(todo eso)

                funcion probabilidad_de_parte(exposicion, nivel_seguridad, capacidades, ...) -> probabilidad_de_parte
                    resultado_parcial =  0.5 * exposicion + 0.3 * nivel_seguridad + 0.2 * capacidades
                    resultado de la función suele ser algo del tipo: 1/1-e^-(todo eso)

        Esos números: 0.3, 0.7, 1.3 son los PARAMETROS de la red neuronals.
        Cómo pongo valor a esos números? Qué valor le pongo? NPI...
        Eso es lo que hace una RED NEURONAL CUANDO APRENDE... eso es el entrenamiento de una red neuronal.
        Lo que hacemos es INVENTARNOS UN VALOR INICIAL (ALEATORIO) para esos parámetros.
        E ir probando sobre datos viejos.

    Cuando trabajamos lo que hacemos es:
    - Defino una aquitectura de red neuronal:
      - Quiero tener 1 capaoculta con 10 perceptrones, que usen función relu
      - Quiero tener 1 capa de salida con 1 perceptron, que use función sigmoide
      Y eso da lugar a TROPECIENTOS COEFIENETES (PARAMETROS) QUE HAY QUE CALCULAR.

      10 variables de entrada * 10 perceptrones = 100 coeficientes/parametros + 10 bias de la capa oculta
      10 perceptrones * 1 perceptron de salida = 10 coeficientes/parametros + 1 bias de la capa de salida
      Total = 121    coeficientes/parametros

      Estamos en redes de MILLARDOS DE PARAMETROS, con miles de neuronas, repartidas en decenas de capas.
      Y no sabemos que es cada capa, ni cada perceptron.
      No sabemos ni interpretar la red neuronal cuando un sistema la calcula.

    Diferencia entre DATO vs INFORMACION.

        Tengo una persona que pesa 150kgs. ESO ES UN DATO
        Pero ese dato transporta mucha información:
        - Su peso/masa                                  MUY PRECISA
        - Talla de la ropa                              S? M? L? XL? 2XL-4XL<< No es tan precisa la infromación pero si es información.
        - La cantidad de calorías que consume           TOTALMENTE.

        Según juntase ese datos, con más datos, podría afinar mucho esas informaciones que no tengo PRECISAS. 

    Le doy una BBDD comomnist que contiene 80k imagenes junto con un fichero que dice que DIGITO REAL es el que se representó en esa imagen.
    Y el programa que entrena la red (el que se va inventando numeritos de los parametros) busca la combinacion de números que hace que 
    al aplicar esa red sobre las 80k fotos que tenbías se acierte en la mayor cantidad posible.


---

    0    0   0   0   0   0   
    0    0   0   0   0   0   
    0    0   0   1   1   0   
    0    0   0   1   1   0   
    0    0   0   1   1   0   
    0    0   0   1   1   0   
    0    0   0   1   1   0   
    0    0   0   1   1   0  
    0    0   0   1   1   0  
    0    0   1   1   1   1  
    0    0   0   0   0   0  
    0    0   0   0   0   0   
    


    100 variables               programas(perceptrones)
    p1  (0-1)
    p2  (0-1)                       hay_mas_arriba_que_abajo    (0-1)       \
    p3  (0-1)                                                                > Cuál es el número representado
    ..                              hay_mas_izquierda_derecha    (0-1)      / 
    p100  (0-1)                         ....
    ^^^^                                ^^^^
    datos                           información que he extraído de los datos
                                    aprendizaje!

                                        Ese aprendizaje le puedo usar para muchas cosas:
                                            -> Reconocer números que se muestra
                                            -> Di si el número es menor o mayor que 5
                                            -> Clasificar números pares e impares
                                    El aprendizaje lo puedo usar para muchas cosas


            100 pixels (10x10)

                p1
                p2              CAPA 20 perceptrones    CAPA OCULTA con 10  CAPA 20 perceptrones   CAPA DE SALIDA  (100 pixels)
                p3                  P1                      Q1                  T1                   a1
                p4                  ...                     ...                 ...                   ...
                p5                  P20                     Q10                 T20                   a100
                p6
                p7
                p8
                p9
                ...
                p100




    hay_mas_arriba_que_abajo  
        p1 *1 +p2 * 1 + p3 * 1 + p4 * 1 + p5 * 1 + p6 * ...+ 1 * p50
        + p51 * -1 + p52 * -1 + ... + p100 * -1


        Igual pixels de cantidad arriba que abajo: SI 0, 1, 2, 8
                                                   NO 6  9  4

        Igual pixels de cantidad izquierda que derecha
        Igual de pixels en el centro que en los lados
        Igual de pixels en las diagonales

PREGUNTAS:

> Qué significa entrenar una red neuronal? 

Le doy datos de entradas y salidas esperadas para ese conjunto de datos de entrada y se calculan todos los coficientes (parametros) que minimizan la tasa de errores sobre ese conjunto de datos y sus salidas esperadas.

>Qué significa que una red neuronal aprende?

Que mejora su tasa de exito en la tarea concreta que le hemos asignado (obtener X salida concreta a partir de una entrada concreta)

>A más bajo nivel, cómo(dónde) ocurre ese aprendezaje?

En los perceptrones de las capas ocultas.
Cada uno de ellos es una función matemática que REPRESENTAN UN CONCEPTO/FACTOR... para nosotros ininteligible (veo solo funcion17(p1, p2, ..., p100) y usa unos numeritos para esos argumentos que se van ajustando durante el entrenamiento)... luego ya ni se tocan.

Esos conceptos/factores es lo que la red ha aprendido a reconocer en los datos de entrada para poder realizar la tarea que le hemos asignado.
Lo ha aprendido la red... A mi me da esos numeritos... pero yo no los interpreto directamente.

    def funcion17(p1, p2, ..., p100):
       combinado = p1 * w1 + p2 * w2 + ... + p100 * w100 + b
       return activacion(combinado)

    def activacion(x): (sigmoide, tanh, relu)
       if x > 0:
           return 1
       else:
           return 0

    Qué significa esto? NPI para mi.. para la red si representa alg. Y conceptualmente representa algo.
    Solo que yo no se interpretarlo directamente.

> Una vez entrenada una red neuronal puede ir aprendiendo más?

NO. Ya queda cerrada. Con esos numeritos que se han calculad, con esa arquitectura...
Que aprenda más es:
- Cambiar arquitectura y volver a entrenar la red con los datos que tenía.. a ver si hay suerte \
- Añadir más datos de entrenamiento y volver a entrenar la red existente                        / MILES DE HORAS DE COMPUTACION !


    Eso es GPT 5.5... una red neuronal, ya entrenada y cerrada, con sus numeritos calculados y su arquitectura definida.
    Eso no aprende más.
    Dentro de 3 meses me sacarán GPT 6... con su arquitectura y otros numeritos ya definidos... que seguramente dé una mejor tasa de éxito en las tareas que le asignen. Esperemos!
    Y a los 4 meses (y otros 400M€ de inversión en entrenarla) me sacarán GPT 6.5... y así sucesivamente.

Una IA no aprende más con el tiempo!

---

# Herramientas de Chat que nos sirven para hablar con esos programas (modelos de IA)

CHATGPT no es una inteligencia artificial. i tampoco un modelo de lenguaje.

    HUMANO     ->     HERRAMIENTA DE CHAT    -> ALGUIEN

    Esto lo usámos desde los 90.
    En su momento lo petaba el messenger... en los 90-2000s.

    Hoy usamos mucho: Zoom, Slack, Teams...

    CHAT GPT Es lo mismo... solo que al otro lado en lugar de haber un ALGUIEN hay un modelo de IA ya entrenado.

    HUMANO -> mensaje -> HERRAMIENTA DE CHAT -> manda la pregunta a ---> Modelo de IA (LLM)
                            CHAT-GPT                                        GPT5.5, Claude Opus 5.5...
           <---------------                <-   respuesta(texto)  <---

    Chatgpt es solo una herramienta de chat... que al otro lado pone una IA (modelo de lenguaje) ya entrenada.

    Qué le llega al modelo de IA?
        - el mensaje que yo he escrito? SI... pero no solo. PROMPT.

Al modelo de lenguaje le llega un texto mucho más grande que mi prompt.
Le llega también TODO lo que ya hemos hablado de antemano... el historial de la conversación.
Cada vez que mando algo, y la IA (el modelo me contexta) la herramienta de CHAT va agrupando todo eso... en un STRING (TEXTO MU GRANDE), que es lo que manda cada vez al modelo de IA.

    Mensaje 1 del humano   --->   CHAT ----> MENSAJE QUE MANDA A LA IA (contiene el mensaje 1 del humano ) -> IA
                                            <--- respuesta 1 de la IA---------------------------------------
                <-respuesta1 de la IA -  la herramienta de chat guarda la respuesta
    Mensaje 2 del humano   --->   CHAT ----> MENSAJE QUE MANDA A LA IA (contiene el mensaje 1 y 2 del humano y la respuesta 1 de la IA) -> IA
                                            <--- respuesta 2 de la IA---------------------------------------
                <-respuesta2 de la IA -  la herramienta de chat guarda la respuesta
    Mensaje 3 del humano   --->   CHAT ----> MENSAJE QUE MANDA A LA IA (contiene el mensaje 1, 2 y 3 del humano y las respuestas 1 y 2 de la IA) -> IA

    LA IA es solo un programa que COGE UN TEXTO DE ENTRADA Y DEVUELVE UN TEXTO DE SALIDA. nada más.


    HUMANO      HERRAMIENTA DE CHAT             MODELO DE IA
    HOLA! ->    HOLA!------->    
          <---  se lo anota                  <--Hola cómo estás?
    Hola! ->    HOLA!+ Hola cómo estás?+ Hola!------->    
          <---  se lo anota                  <-- Ya te saludé antes!  

    En cada iteración (comunicación) no recibe solo el último mensaje. LO RECIBE TODO!
    Cuando llevo una hora hablando con él.... le llegan 50k palabra, aunque yo solo escriba "HOLA"

        Los modelos son muy simples; FUNCIONES QUE RECIBEN UN TEXTO Y DEVUELVEN UN TEXTO.. y no guardan dentro nada! No tiene BBDD .. no tiene ficheros...
    
    La herrramienta de chat, de hecho, no manda solo mi mensaje último + historial.. aprovecha para añadir un huevo más de cosas al mensaje = CONTEXTO!

    Contexto es el TEXTO / MENSAJE que recibe la IA (modelo de lenguaje) en cada iteración, que incluye mi mensaje, el historial de la conversación y cualquier otra información adicional que la herramienta de chat decida añadir. Por ejemplo: Mi nombre!

    De hecho lo que recibe el modelo suele empezar algo así como:
```md
    ERES UN MODELO DE LENAGUJES QUE TE ESTAS EJECUTANDO DENTRO DE CLAUDE CODE en un VSCODE dentro de un entorno con las siguientes características:
    - MACOS  v13.4.1
    - Máquinas con 128Gbs de RAM
    - 18 Cores I7 Xeon
    - SSD de 2TB
    - VSCode tiene la versión 1.23.45
    - LA versión de la extensión Claude code es 1.0
    Estás usando un token para el usuario: Iván Osuna
    Estas son las interacciones previas que has tenido con el usuario:  
    - Mensaje 1 del usuario: "Hola"
    - Respuesta 1 del modelo: "Hola, ¿cómo estás?"
    
    Nuevo mensaje s qu te acaba de mandar: 
    "Hola de nuevo" <<<< PROMPT 
```

Una cosa es el prompt (lo que yo escribo) y otra cosa es el contexto (que es lo que recibe la IA en cada iteración)

De este tipo de herramientas hay muchas:
- Claude code
- Github Copilot
- Gemini
- ChatGPT
- Codex

# Agente

Con esto en la cabeza, podemos pasar al concepto de AGENTE!

Un agente es la combinación de:
- Una herramienta de comunicación que interactúa con un modelo de IA
- El modelo de IA
- El contexto que se va generado incrementalmente en cada iteración de la conversación
- Un entorno de ejecución de programas, donde la IA (el modelo) puede pedir a la herramienta de comunicación que ejecute programas que ella va escribiendo.

Y ESTO LO CAMBIA TODO!
Hasta ahora (2 años atrás) las IAs me contestaban con un texto, cuando les mandaba un texto (mensaje).
Ahora es igual... solo que ese texto puede contener PROGRAMAS y COMANDOS que la IA genera bajo demanda! E instrucciones a la haerramita de chat para que ejecute esos comandos/programas dentro de un entorno de ejecución.
E instrucciones para que la salida de esos comandos le sea mandada de vuelta a la IA de inmediato, sin intervención humana, y así en bucle... hasta que la IA DECIDA que ha terminado lo que sea que estuviera haciendo. Y ya genere una respuesta final al humano.

Un agente es una IA a la que hemos dado capacidad para ejecutar programas (existentes o que puede crar bajo demanda) y que recibe en automático la salida de esos programas, integrándola en su contexto de conversación para decidir los siguientes pasos a seguir.

El CONTEXTO (lo que recibe la IA) ahoratambién incluirá los comandos/programas que ella solicite a la herramienta de comunicación que ejecute y sus salidas!

Y NO SE SI SOIS CONSCIENTES DE LO QUE ESTO IMPLICA? POR QUE LO CAMBIA TODO!
Hoy en día con un programa PUEDO HACER CUALQUIER COSA EN EL MUNDO FISICO, OJO!
- Puedo frenar un coche
- Puedo abrir un embalse de una central hidroeléctrica
- Puedo hacer un ciberataque que desconecte centrales eléctricas
- Puedo mover un ascensor!

El ir generando ese contexto (MEMORIA.. donde se escriben OBJETIVOS) y el que la IA tenga oportunidad de reejecutarse a si misma sin mi intervención,le confiere unas propiedades muy similares a las de la CONCIENCIA HUMANA!

YA NO SOLO ME CONTESTA SINO QUE HACE COSAS!
Y esas cosas pueden tener impacto en el mundo de las personas.

> IA, ayudame a disminuir el número de errores que tengo en el entorno de producción! (1)

Puede coger directamente y borrar todas mis apps del entorno de producción, asi no hay errores.

En muchos casos creamos no un agente, sino muchos agentes!
Cada uno encargado de un tipo de tareas.. y los pongo a trabajar, hablando entre si.

La herramienta es la que muchas veces limita lo que el modelo puede hacer.. y cuando intenta ejecutar algo, a veces me pregunta: LE DEJO QUE LO EJECUTE? SE LO EJECUTO?

Todo esto es lo que podemos hacer hoy en día.
Un agente es otro concepto... al de una IA generativa.

Una IA generativa es un programa que le paso un dato y genera otro nuevo:
    texto -> texto
    Ejemplo:
        Reclamación original:
            Me han cobrado 4 veces cabrones...
        Datos del sistema de facturación:
            Factura día 01/01/2024 cobrado: concepto 1
            Día 02/01/2024 cobrado: concepto 1
            Día 03/01/2024 cobrado: concepto 1
            Día 04/01/2024 cobrado: concepto 1  
        Tarea:
            Escribir un mensaje de disculpa al cliente y que nos ponemos con ello... muy empático
    
    SALIDA:
        Estimado cliente,

        Lamentamos profundamente el inconveniente causado por los cobros duplicados. Hemos revisado nuestro sistema de facturación y confirmado que se han realizado cuatro cargos por el mismo concepto. 

        Nos estamos ocupando de corregir esta situación de inmediato y nos aseguraremos de que se le reembolse cualquier cargo indebido. Agradecemos su paciencia y comprensión mientras resolvemos este problema.

        Atentamente,
        El equipo de atención al cliente

            ^^^ ESTO ES UN MODELO DE IA GENERATIVA

Esto es muy distinto de un agente!
El agente REPRESENTA UNA PERSONA! Que sigue un objetivo, que interactua, que busca, que investiga y toma decisiones para cumplir su objetivo.
Un agente usa una IA.. y le hace 500 llamdas.. y en paralelo ejecuta 500 comandos... y accede a mis bbdd... el va decidiendo según el CONTEXTO!

A estos agentes les puedo configurar servidores MCP.
MCP es un protocolo definido por ANTROPIC (Model Control Protocol) para que una IA, usando una determinada herramienta de comunicación, pueda interactuar con otros sistemas y agentes para realizar actividades o extraer información adicional.
Por ejemplo, puedo configurar un servidor MCP en mi agente para que puedaacceder a mi BBDD de producción (dios quiera que en solo lectura).

Puedo montar un AGENTE queme ayuda a ofrecer primer nivel de atención a un cliente cuando reclama y derive el problema al equipo correspondiente según la naturaleza del mismo... que sepas que tenemos 10 equipos en la empresa: 
    1. Soporte técnico
    2. Facturación
    3. Atención al cliente
    4. Ventas
    5. Marketing
    6. Recursos Humanos
    7. Legal
    8. Desarrollo de producto
    9. Operaciones
    10. IT

El agente, al recibir una reclamación, podría analizar el contenido del mensaje, determinar a qué equipo corresponde y derivar la incidencia automáticamente, mientras mantiene un registro de todas las interacciones y decisiones tomadas.

Un problema grande con los agentes es cuando quiero que los flujos, tareas, objetivos, se alcancen por procedimiento más o menos deterministas.
Hay que dar instrucciones muy precisas. VER (1)
Cuando uso agentes, no reemplazo ya una tarea de un sistema.
Reemplazo a una persona haciendo un trabajo completo, no una tarea.
Y necesito instrucciones muy claras.

---

Una IA puede aprender?      NO
Un agente puede aprender?   SI.. metiendo más datos en contexto o en ficheros que le diga en contexto que puede consultar!

---
Podemos usar las IA para:
- Predecir: probabilidad de parte
- Clasificar: Cuál es el número representado
- Generar: Escribir un mensaje de disculpa al cliente y que nos ponemos con ello... muy empático
- Encargase de un trabajo completo hasta llegar a un objetivo: Agente

Pies llegados a este punto, ya solo nos queda ver como AWS puede ayudarme con todos estos trabajos.
- Traducir un texto de un idioma a otro: Generar
- Decirme el idioma de un email: Clasificar (BINARIO/GRUPOS)
- Decirme cúal es el número de factura que hay en un pdf: Predecir (PROBABILIDADES, números continuos)
- Extraer información de un texto: Predecir
- Generar un audio de un texto: Generar
- Generar un texto de un audio: Generar

---

# Qué es AWS?

El cloud de AWS.
¿Qué es un cloud?

CLOUD = CONJUNTO DE SERVICIOS QUE UNA EMPRESA IT ofrece via internet mediante un modelo de pago por uso (no es obligatorio pero es lo habitual), y consumido mediante un modelo de AUTOSERVICIO.

SERVICIOS DE MUCHOS TIPOS:
- IaaS (Infrastructure as a Service)
- PaaS (Platform as a Service)
- SaaS (Software as a Service)
- ...




-------------------------------------------------------------
|                  SimulatePrincipalPolicy                  |
+------------------------------------------------+----------+
|  translate:TranslateText                       |  allowed |
|  comprehend:DetectEntities                     |  allowed |
|  polly:SynthesizeSpeech                        |  allowed |
|  rekognition:DetectLabels                      |  allowed |
|  textract:AnalyzeDocument                      |  allowed |
|  transcribe:StartStreamTranscriptionWebSocket  |  allowed |
|  bedrock:InvokeModel                           |  allowed |
|  bedrock:CreateGuardrail                       |  allowed |
|  cloudshell:CreateSession                      |  allowed |
+------------------------------------------------+----------+
~ $ 