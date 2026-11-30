
IA (Inteligencia Artificial)

-> Modelos de Machine Learning
-> Podemos usar :
    - Clasificar
    - Predecir
    - Generar datos nuevos

-> Tipos de IAs(modelos) en base al tipo de datos que usan:
    - Inputs:           -Outputs:
      - Texto            - Texto
      - Imágenes         - Imágenes
      - Audio            - Audio
      - Video            - Video

Destacan mucho hoy en día: LLM (Large Language Models)
- Recibe texto y generan texto normalmente.
  En algunos casos son capaces de recibir imagenes y generar imagenes. -> Modelos híbridos


Hoy en día, casi todas las IAs (esos modelos) son redes neuronales artificiales.

Fabricantes de modelos:
- OpenAI
    gpt 
    davinci
- Anthropic
    claude
        haiku
        sonnet
        opus
    mythos
    fable 
- Google
    gemini
    veo
    banana 
- Meta
    llama 
- X
    grok 
- ...


Agentes de IA. Combinación de:     <- Está cambiando el mundo tal y como lo conocemos!
- Programa de comuniación con IA
- Entorno donde la IA puede solicitar la ejecución de programas/comandos
- Contexto (que entre otras cosas incluye: Propmpt + histórico de una conversación + ...)

Crear uno de estos modelos es HYPER MEGA CARO! Mucho cómputo + Muchas electricidad + hardware especializado (GPUS, TPUS, etc.)
Crear estos modelos también requiere de cantidades ingentes de datos.

No es solo el entrenar una red neuronal... el usarla es muy caro!: Mucho cómputo + Mucha electricidad + Hardware especializado (GPUS, TPUS, etc.)

Además, un modelo, no deja de ser un programa que hay que instalar, mantener, evolucionar...

Esto provocaba que muchas empresas opten por usar este tipo de programas (IAs) como un servicio (IAaaS: Inteligencia Artificial como Servicio):
AWS tiene muchos servicios que hacen uso de IAs.
Están orientados a proveer funcionalidad de IA dentro de sistemas / aplicaciones empresariales.
No están pensados para individuos, como puede ser :
- Chatgpt
- Claude code
- Gemini chat

El ahorro de costes es ingente al hacer uso de estos servicios:
- Locutar 1 millón de tokens sale como por 10-20€
- Transcribir 1 millón de tokens sale como por 10-20€
- Traducir 1 millón de tokens sale como por 10-20€

Si llevo todo eso a coste humano... alucinas! Son miles o decenas de miles de euros de salario.
Si quiero montar mi propia infraestructura de IA en la empresa, aún optando por modelos gratuitos (que los hay):
- Necesito invertir en hardware especializado (GPUS, TPUS, etc.)
- Vamos a gastar una pasta de electricidad y mantenimiento del hardware.
- Hay que contratar administradores de sistemas para instalar, operar y mantener la infraestructura de IA.
- Necesitamos desarrolladores especializados en IA para facilitar la integración de los modelos en nuestras aplicaciones y sistemas.

ESTO ES CARISIMO!
- El cloud:
  - La infra se comparte con muchos usuarios, lo que reduce significativamente los costes individuales.
  - Suelen tener todo totalmente automatizado.. y ahorran mucha pasta en sysadmins, desarrolladores y mantenimiento en general.
  - Muchas suelen tener sus propios modelos, entrenados para ellas... por lo que no me repercuten el coste de entrenamiento.
      - AWS: NOVA
  - Evitan la necesidad de INVERSION... pago solo por lo que uso, cuando lo uso!
    Para empezar a usarlo no tengo que pagar cuotas de adhesión. Si lo monto en local:
        - Tengo que comprar HARDWARE 
        - Tengo que comprar licencias
        - Tengo que contratar personal especializado para mantener todo funcionando correctamente

Muchas apps y sistemas producidos por las empresas se pueden beneficiar de IAs para AUTOMATIZAR TRABAJOS/PROCESOS.

Pusimos un ejemplo: RECLAMACION DE UNA COMPAÑÍA DE TELECOMINICACIONES / COCHES / SEGUROS

No es nuevo... llevamos años autoamtizando tareas/procesos en app empresariales. Pero lo hacíamos con reglas fijas... 
Y nuestra capacidad para explicitar esas reglas es muy limitada (como humanos).
En muchos casos.. muchas decisiones que los humanos tomamos son a nivel del subconsciente, basadas en experiencia y patrones que no siempre podemos explicar de manera explícita. PALPITO, CORAZONADA, EXPERIENCIA, INTUICION... es muy dificil de explicitar.


En estos escenarios es donde la IA puede aportar un gran valor, ya que es capaz de aprender patrones complejos a partir de grandes cantidades de datos y tomar decisiones basadas en esos patrones, incluso cuando no podemos explicarlas de manera explícita.
Ejemplos muy evidentes:
- Traducción
- Locutar 
- Transcribir
- Identificar emociones
- Identificar objetos/datos dentro de una imagen o vídeo o audio
  - Escuchar un audio y saber que lo que está sonando es una persona escribiendo en un teclado!

Todo esto cambia la forma de relacionarlos con las computadoras / programas

Y cambia el tipo / la naturaleza de las tareas que me puedo plantear el automatizar.

Hemos visto algunos servicios de AWS muy enlatados:
- AWS Translate   |
- AWS Transcribe  | No eljo ni el modelo de IA que se usa.
- AWS Polly       |

Hemos visto algunos menos enlatados:
- AWS Bedrock     | Puedo elegir el modelo de IA que quiero usar, puedo configurar ciertos parámetros de ese modelo: P/K valor, Temperatura, etc.

Vimos como la misma tarea la podíamos realizar con distitnos servicios:
- Traducción con AWS Translate
- Traducción con AWS Bedrock

Trabajar con algo como Bedrock me ofrece más libertad... y la posibilidad de diseñar automatizaciones (PROGRAMAS) más complejas y adaptadas a mis necesidades... aunque en general son más caros.

AWS Translate nos cobraban 16 € o por millón de tokens a traducir.
AWS Bedrock.... depende del modelo que coja:
    - Modelos de 0.5€ por millón de tokens
    - Modelos de 40€ por millón de tokens
A veces pensamos que poner un modelo barato me trae a cuenta... pero tiene problemas:
- A ver si el resulatdo producido me sirve, cumple con mis necesidades.
- En AWS Translate 1M de tokens significa 1M de palabras a traducir
- En AWS Bedrock 1M de tokens no necesariamente significa 1M de palabras, además de las palabras mandaba un PROMPT!
 -  Si el texto a traducir es enorme, el tamañó (tokens) del prompt se diluyen. a nivel de costes entre el total de lo que voy a traducir.
 -  Si el texto a traducir es muy pequeño, el coste del prompt puede ser significativo en comparación con el total de tokens a traducir.

Es imprescindible lo primero de todo hacer un análisis de costes y beneficios, evaluando si me interesa más un determinado servicio u otro.
Las diferencias pueden ser de hasta 2 órdenes de magnitud.
Puedo pasar de pagar 100€ a pagar 10.000€ por el mismo trabajo.

# USO DE ESTOS SERVICIOS

No están pensados para humanos.
Son servicios que integro dentro de sistemas. Principalmente por 2 vías:
- Peticiones HTTP (mando un JSON/otros datos adicionales-audio,imagen-) y recibo una respuesta con un JSON(otros datos adicionales: audio/imagen)
  Usar protocolo REST. Apis REST...Real
  mente REST no es un protocolo.. es un conjunto de restricciones que aplicamos a las comunicaciones HTTP para que cumplan con ciertos principios de diseño.
  De cara a nuestro sistema la implementación de la integración la podremos hacer de muchas formas:
    - peticiones http
    - cliente propio del cloud
    - librerías específicas que me ofrezca el cloud de algunbos de los servicios que quiero integrar para los lenguajes de programación que yo utilice.
- Trabajos batch. Le dejo a AWS en una ruta acesible 4000 documentos que me han llegado hoy y que quiero traducir... Y ya lo va haciendo en algún momento... Hora arriba / hora abajo. Esto sale mucho más abrato que lo otro. En algunos casos, la mitad o más.
  Es ideal para grandes volúmenes de datos donde la latencia no es crítica.


# QUE NOS QUEDA

Por un lado, algunos servicios enlatados adicionales que aún no hemos tocado:
- Textract. Extracción de textos desde documentos/Imágenes
- Comprehend. Análisis de sentimientos, entidades y otros aspectos de textos.
- Rekognition. Análisis de imágenes y vídeos para identificar objetos, personas, texto, actividades y más.

No hemos hecho nada aun de AGENTES de IA:
- Bedrock Core Agents. Permite crear agentes de IA que pueden interactuar con otros servicios y realizar tareas complejas de manera autónoma.

Además, hay funcionalidades más avanzadas de algunos de los servicios que si hemos visto que aún no hemos explorado en detalle:
- Guards. Permite definir políticas de seguridad y restricciones para el uso de modelos de IA, asegurando que se cumplan ciertos criterios antes de ejecutar acciones.
- Crear glosarios para transcripciones y traducciones, permitiendo definir términos específicos y su traducción o interpretación correcta en distintos contextos.

---

# AGENTES de IA

Posiblemente a nivel empresa los agentes es lo que inicialmente MENOS VALOR ECONOMICO ME VAN A ENTREGAR... y la configuración de agentes es mucho más compleja que la integración directa de los servicios de IA mediante APIs o trabajos batch.
Cosas como:
- Resumir
- Extraer información de textos, imágenes, documentos
- Traducciones
- Identificación de Entidades
- Clasificación de contenidos
- Generación de respuestas automáticas
Siempre empiezo por eso, dentro de la integración de IAs en un sistema empresarial!

Los agentes me permiten AUTOMATIZAR PROCESOS/SUBPROCESOS! no tareas! Dodne la toma de decisiones NO ES EVIDENTE! No es fácil explicitarla mediante reglas!

El agente de IA reemplaza a un humano para un proceso MAS COMPLEJO!
Eso si... dentro de ese proceso habrá muchas tareas, que pueden ser realizadas por una IA o un programa experto o un triste script. El valor del agente radica en su capacidad para coordinar y tomar decisiones sobre esas tareas de manera autónoma, asegurando que el proceso completo se ejecute de forma eficiente y coherente. No en las tareas en si.

Es más... muchas de esas tareas quiero que se ejecuten de la forma MAS DETERMINISTA POSIBLE!
Si por mi fuera TODAS SERIAN TRISTES SCRIPTS / PROGRAMAS TRADICIONALES! => DETERMINISMO! VELOCIDAD! CONFIABILIDAD! AHORRO!
Y dejo el agente de IA solo para la orquestación de esas tareas dentro del proceso complejo.

A nivel personal usamos agentes de IA para muchas cosas:
- Ayudarnos con los entrenamientos/dieta
- Ayudarnos a escribir programas (desarrollar software)
- Ayudarnos con nuestra agenda, calendarios...
- En un uso privado o en entorno laboral.

Y SOY QUIEN habla con el AGENTE!

Aquí estamos en otra cosa!
Vamos a montar un programa/sistema que éll habla con el agente!
Es decir, hay una parte de ese programa TAN COMPLEJA, que requiere la intervención de un agente de IA para tomar decisiones y coordinar las tareas necesarias para completar el proceso de manera eficiente y coherente.

---

Una de las apps que yo me estoy montando es una app que EDITA VIDEOS DE FORMACION por mi! Reemplaza a un EDITOR DE VIDEO PROFESIONAL!

Este programa arranca con:
- Una carpeta llena de:
  - Videos grabados de mi careto! explicando cosas (MICROFONO PROPIO de las cámaras que uso = CUTRE)
  - Capturas de pantalla, donde interactúo con diferentes aplicaciones o muestro información relevante = MICROFONO PROPIO.. del ordenador, que se oye como el culo
  - Archivos de audio de micrófonos más profesionales.
  - Puede ser que tenga o no un guión escrito de antemano.
  - Música que quiero usar como sonido ambiente
  - Efectos de sonido adicionales
  - Imágenes o gráficos que quiero incluir en el video
- Además doy ciertos parámetros de configuración... normalmente se heredan de unos defaults.

El objetivo... Con el mínimo de intervención humana, que salga un video listo para publicar.

---
Qué debe hacer el programa?
- Transcibir todos los audios de todos los micrófonos se transcribe. PARA QUÉ?
  - Para generar 15 minutos de contenido.. quizás grabas 40 minutos.
    - Muchas frases repetidas a medias... donde te has trababo
    - Muchos concepto reexplicados de nuevo
    - Muchas veces que te quedas callado, simplemente pensando en cómo va a explicar lo siguiente.
    Esos 40 minutos grabados, hay que cortarlos... y dejar solamente los trozos que SI APORTAN VALOR. 
    Cómo se hace eso?

    La decisión de si algo vale o no vale es evidente? NADA EVIDENTE!
    La decisión de quitar un trozo no es sencilla...
    Quizás yo he contado algo, pero no me gusta como ha quedado.. me parece lioso... y lo reexplico de otra forma a continuación.
    Sería necesario un programa que entienda (POR SI SOLO) de que estoy hablando en cada momento del video, para poder decidir qué partes son valiosas y cuáles se pueden eliminar. Puedo hacerlo yo a mano... yo sé , dentro de mi cabeza, el porque  he grabado una cosa... pero esa información SOLO ESTA DENTRO DE MI CABEZA.
    Lo primero que hace falta no es solo transcribir... que eso es más o menos FACIL! ESO LO HACE UNA IA!
    Lo necesario y complejo es ENTENDER de qué estoy hablando en cada momento del video, y determinar qué partes aportan valor y cuáles se pueden eliminar. Determinar CUANDO un trozo del video está hablando de lo mismo que el trozo anterior, solo que mejor explicado... y por ende, todo el trozo anterior debe ser eliminado.
    Cómo hago un programa que tome esas decisiones? Qué reglas (IFS) le pongo al programa? IMPOSIBLE!
    No sabemos hacerlo!
    Si sabría decirle a otro humano lo que debe hacer... más o menos:
    - Le lees toda la transcipción.
    - Frases donde me trabe y que luego las recomience, las borras (las primeras).
    - Frases.. o párrafos completos, donde ves que estoy contando lo mismo que ya he contado pero mejor, las mantienes, pero borrar las anteriores.
    - Si ves que se me cuela alguna muletilla o palabra de relleno innecesaria, la eliminas. ehh....
    - Aprovechamos para revisar la ortografía ... el programa que transcribe no siempre acierta con la ortografía.
      - Kubenetes, YAML y flipan.
      - Luego hay palabras, y no pocas que se pronuncian igual pero se escriben distinto, como "baca" y "vaca", "haya" y "halla", etc.
      - La que hay que usar (la transcripción que hay que usar) depende de qué? del contexto.. que hay que entenderlo! SU SIGNIFICADO... saber de qué estamos hablando. Esto lo tiene que hacer el programa en automático.
      - La transcripción sale sin organización: Sale una frase gigante... de miles de palabras...
        Queremos aquello organizado por PARRAFOS / SECCIONES.
        - De ellos puedo generar mejor los subtitulos (frases completas y signos de puntuación claros) 
        - Para youtube por ejemplo, se puede crear un AMPA NAVEGABLE DEL CONTENIDO DE VIDEO, dode el video se parta en secciones LOGICAS! dependeido de lo que se está hablando en cada momento.
    El humano que hiciera este trabajo, tendría mucha información adicional que yo no tendría que contarle (El tipo de video que estoy haciendo, el tipo de lenaguje que quiero usar...) Cómo le hago llegar toda esa información al programa?

    Es un programa donde hay que ir tomando decisiones bajo la marcha.
    Al leer una frase, quizás algo no se entiende... y hay que revisar si alguna palabra está mal escrita y eso dificulta el entendedimiento de la frase...
    Si tiene faltas de ortografía.. en paralelo con buscarle su hueco/significado dentro del contexto que se está hablando... ESTO ES MUY DIFÍCIL.
    No es unp programa que vaya linea a linea mirando cada palabra si existe en un diccionario. ESTO ESTÁ CHUPAO!

    OJO... el programa tiene libertad, pero hasta cierto punto... lo que salga debe ser fiel en lo más posible a el audio original... No puede reescribir cosas.

    Esto es lo que hace un agente. El programa arranca con un OBJETIVO!
    Y va tomando decisiones según avanza... para conseguir el objetivo. Lo que pase entre medias... NPI! Y en cada caso será un mundo!

  - Generar subtítulos en automático... en qué idioma? Por supuesto en el que lo hablo (Accesibilidad/comodidad)
    - En otros idiomas.. para lo cuál lo primero será TRADUCIR EN AUTOMATICO.
- Sincronizar los audios de los microfonos con los audios CUTRES de los videos. Para esto no se usan las transcripciones... Se usan las formas de las ondas de audio.


Mi programa:
- Lo primero transcribe todos los audios.                                                       IA de transcipción
- Después se sincronizan todas las fuentes de audio entre si, dando lugar a un reloj UNICO.     Lo hace un programa a huevo! PYTHON
- Hay que juntar todas las transcripciones sincronizadas con el reloj único.
  - A lo mejor una palabra no se entiende bien en un micro, pero se entiende mejor en otro.     Lo hace un script a huevo!
- Hay que montar un guio... decidiendo lo que se queda, lo que sale, arreglando sintaxis y ortografía... Reorganizando los textos.
  Esto lo hace un agente de IA


Un agente (desarrollo) genera mi programa.
Ese programa tiene parte escrita en lenguajes tradicionales: PYTHON
Y otra parte del programa es ejecutada por OTRO AGENTE de IA.
El primero (desarrollo) genera instrucciones (PROMPTS) para el segundo agente, que el segundo agente ejecuta sin intervención humana en tiempo de ejecución.
En tiempo de ejecución el primer agente no entra.. ese desarrolla el programa.
Ese programa (Agente de IA incluido-el segundo-) se despliega dentro de un cluster de kubernetes!
El segundo agente es invocado dese un programa PYTHON!

---

# Modelo de IA vs Agente

Modelo de IA es un programa que recibe una entrada, hace su trabajo concreto y devuelve una salida.
Agente de IA es un programa que recibe una entrada, hace su trabajo complejo y devuelve una salida.

Y no son ni parecidos...
Cualquier programa recibe una entrada, hace su trabajo y devuelve una salida. Un script de python.

Lo que cambia entre un modelo de IA y un agente de IA es cómo hace el trabajo.

- Modelo de IA tiene asociada una RED NEURONAL... los datos que recibe son la entrada a la red neuronal.. y lo que devuelve la red neuronal es la salida del modelo. De hecho, el modelo es la red neuronal.
- El agente, usa un modelo (una red neuronal)... pero no una vez... la usa muchas.
- Al agente se le fija un OBJETIVO! a la red neuronal no. La red hace lo que hace.
- Y hace uso ITERATIVO del modelo para conseguir su objetivo.
- Una llamada a un agente puede acabar en 200 llamadas al modelo de IA asociado.
- Además, el modelo de IA tiene la posibilidad de crear/solicitar la ejecución de programas... en un entorno de ejecución controlado y con una serie de herramienats habilitadas. Y la salida de esos programas se manda de nuevo al modelo para seguir procesando.
- Con agentes tabajamos con el concepto CONTEXTO!
- Una IA no tiene CONTEXTO, tiene un promp = datos de entrada que recibe en cada llamada.
- El agente tiene CONTEXTO, que perdura! que se va incrementando!
- Internamente el contexto es lo que se manda como prompt al modelo de IA en cada llamada, pero incluye información acumulada de interacciones previas.

    USUARIO -> prompt -> IA -> respuesta      Esto es como usamos una IA!

    USUARIO -> prompt -> Agente -> contexto -> IA -> respuesta final
                                        ^      |
                                        |      v
                                        +-  respuesta parcial
                                        |      |
                                        |      comandos/programas   QUE SE EJECUTAN
                                        |      |
                                        |      v
                                        +---- salida (resultado de la ejecución)

                                     ^^^^^^^^^^^^ Ocurre en
                                      bucle
                                      Y YO NO CONTROLO EL BUCLE!
                                      Lo controla la IA
                                      Es la que decide si debe llamarse a si misma de nuevo, hasta que considere que ha alcanzado su objetivo.

 Transcribir un audio: IA

                        whisper
    USUARIO -> audio -> IA (1) -> texto transcrito
                ^^^
                prompt / entrada de la IA

  Traducir un texto: IA

    USUARIO -> texto -> IA -> texto traducido
                ^^^
                prompt / entrada de la IA

  Buscar una cara en un fotograma: IA

    USUARIO -> fotograma -> IA -> posición de la cara encontrada
                ^^^
                prompt / entrada de la IA


  Dejar un guión guay: Agente de IA  

    USUARIO -> frases de mierda transcritas      -> Agente -> contexto(A) -> IA (2) -> guión final
               ficheros con posiciones de caras                   ^         |
               ...                                                |         v Haciéndose preguntas
                                                                  |           Lanzando sutareas
                                                                  +--------   Produciendo respuestas parciales

Puedo usar la misma IA como IA (ver 1) o dentro de un agente (ver 2)!
Los modelos de IA que usamos en agentes son LLMs (modelos lenguaje.)
No puedo usar whisper para montar un agente.

contexto(A) contiene:
- Prompt
- frases de mierda transcritas
- ficheros con posiciones de caras
- Instrucciones operativas de alto nivel 
- Instrucciones operativas de bajo nivel
- ...
- Con el tiempo se irán añadiendo aquí:
  - Resultados de ejecuciones previas de comandos/programas
  - Respuestas paciales de la IA
  - Respuestas finales de la IA
  - Nuevos prompts mios.

Y LO IMPORTANTE ES QUE EL CONTEXTO PERDURA!
                                   --------

# Cosas que definimos en un agente!

Habilidades (SKILLS).
    - Instrucciones operativas de bajo nivel
    - Indican el PROCEDIMIENTO QUE DEBE SEGUIRSE para realizar un determinado TIPO DE TAREA.
    - Ejemplo:
      - Si necesitas transcribir un audio, llama a un modelo Whisper, con estos parámetros... y captura su salida.
      - Tienes un modelo whisper instalado en tal ruta.

    Que pasaría si NO defino esta skill y el agente (IA) decide que necesita transcribir un audio? NPI
    - Puede decicir que como no tiene nada a mano para transcribir... que pasa: PURA VAGUERIA
    - Puede ser un motivao! Y decidir a instalarse un modelo de IA de última generación, en el entorno local.. llamarlo con la mas alta configuración/calidad... Y quizás dentro de 4 horas tenga el resultado...
    - NPI

    Y qué pasa si SI DEFINO ESTA SKILL  y el agente (IA) decide que necesita transcribir un audio? NPI
    Lo único que tengo algo más de probabilidad de que siga mis instrucciones.
    CRUCEMOS LOS DEDOS Y PONGAOS PEREJIL A SAN PANCRACIO.. a ver si quiere!
    ES TAN TRISTE COMO ESO! En general son atentos...

    Cuanto más insistente sea y más cierre, mejor me harán caso.
    Pero aprovecha cualquier hueco.
    Muchas veces no juego solo a lo que deben hacer sino también a lo que no! ESTO ES IMPRESCINDIBLE!
    - Ejemplo:
      - Si necesitas transcribir un audio, llama a un modelo Whisper, con estos parámetros... y captura su salida.
      - Tienes un modelo whisper instalado en tal ruta.
      - Y NO SE TE OCURRA HACERLO DE NINGUNA OTRA FORMA
      - Y BAJO NINGUN MOTIVO TE PONGAS CREATIVO

    Es imprescindible CERRAR MUCHO LAS INSTRUCCIONES Y NO DEJAR NINGÚN HUECO A LA INTERPRETACIÓN.
    Es imprescindible CERRA CAMINOS por los que no quiero que el agente se desvíe.

Estos ficheros pueden ser muy complejos y largos.

Cuando tengo unos agentes que saben hacer decenas de cosas (tipos de tareas)... estos ficheros pueden ser muy grandes... y los junto uno detrás de otro para pasarlos al agente (en el contexto)...

La realidad es que si hago eso, vuelvo al agente (IA) loca. 
Imaginad a un humano... que le pido que revise una factura.
Y le digo, te voy a explicar como:
- Revisar facturas
- Revisar expedientes
- Revisar mi correo
- Transcribir audios
- Analizar datos
- Generar informes
- Realizar búsquedas en bases de datos
- Gestionar agendas y calendarios
- Y ahora quiero que me revises esta factura!

Tiene esto sentido? NO
Ya cuando vaya a revisar la factura, se le ha olvao como revisar facturas!
Para evtar esto se trabaja de otra forma.

Los archivos de skill tienen 2 partes:
- Cabecera:                                                                               YAML
  - Nombre de la skill
  - Descripción breve de cuando debe usarse la skill
- Cuerpo: que detalla el procedimiento a bajo nivel                                       MARKDOWN

En el contexto solo se incluyen inicialmente las cabeceras de las skills, para que la IA sepa qué habilidades tiene disponibles sin abrumarlo con todos los detalles del procedimiento a bajo nivel. 
Cuando la IA tenga que hacer una tarea, solicita a su entorno de ejecución que cargue completamente el cuerpo de la skill correspondiente, para que pueda seguir el procedimiento a bajo nivel sin perder información.

Tan importante es definir bien los pasos (CUERPO) como la cabecera.
Si tengo los pasos guays pero una cabecera de mierda, la IA puede no elegir cargar la skill para una tarea... porque no identifique que le es necesario.
La descripcion que ponemos en la cabecera es IMPORTANSISIMA!
Una sola linea, clara y precisa, que diga en que casos debe usarse esa skill!

Cuando monto un agente acabaré con las skills que hagan falta...1 o 200.

Dentro del cuerpo de la skill, podré dar instrucciones muy deterministas:
- Ejecuta este comando y toma la salida, que va separada por tabuladores.
O instrucciones poco deterministas, que dejen margen de actuación al agente.
- Quiero que me dejes el guión niquelao.
  Para ello, intenta entender lo que quería transmitir la persona que hablaba. 


> Cómo proceder al recibir una reclamación en mi empresa de telefonía?

- Entender un poco de lo que habla la reclamación
- Identificar al cliente
- Ver si lo que se está reclamando tiene sentido o no!
   - Tengo que consultar unas BBDD... aquí hay 10
- Le hemos jodido mucho!
- Le ha pasado esto ya mas veces y no le estamos respondiendo o le estamos mareando
- Le contestas en tono empático, pero sin ser condescendiente.
- Ofreces una solución o alternativa viable para resolver la reclamación. Si es que no debes escalar el problema... Quizás debes escalar:
- Por ejemplo, si es una factura que se leha cobrado 2 veces.. está muy claro el tema: Solicitar el reembolso correspondiente al dpto de reembolsos.
- Pero si es un problema de interpretación de la letra pequeña del contrato... UFF.. pásalo a jurídico que le contesten ellos.. o que al menos te den su valoración.

Esto es algo que podría tratar de autoamtizar vía un agente de IA.
Al que le dría instrucciones NO DETERMINISTAS.
Aqui tienes bbdd. Úsalas bien... solo accede a la que debas.
No expongas información sensible al cliente.
    Qué es información sensible? Ostias.. pues yo que sé.. el nombre, el nombre del empleado que le aprobó. NO SE!
    Es de sentido común... Cuando vea un dato te digo si es sensible o no. Pero no me pidas ahora la lista que no se dartela!

---

# CONTENEDORES? Docker, podman, Kubernetes

Contenedor es un entorno aislado dentro de un Sistema Operativo Linux donde correr procesos.
Son una alternativa a las máquinas virtuales.
Las máquinas virtuales las usamos para tener: un entorno aislado dentro de un Sistema Operativo donde correr procesos (apps, comandos).
Son como máquinas virtuales pero mucho más ligeras.,.. porque NO LLEVAN UN SISTEMA OPERATIVO DENTRO... comparten el kernel del sistema operativo anfitrión (gracias a funcionalidades que existen en LINUX). Esto permite que los contenedores sean rápidos de iniciar y consumir menos recursos que una máquina virtual completa.
Una máquina virtual, su HDD sopn gigas... el de un contendor Kbs o MB como mucho.
Una máquina virtual para arrancar necesita 2o 3 Gbs de RAM... un contenedor Kbs o MB como mucho. Si es una mega aplciación se puede ir a algunos Gbs.

Y esto que tiene que ver con AGENTES?
> Además, el modelo de IA tiene la posibilidad de crear/solicitar la ejecución de programas... en un entorno de ejecución controlado y con una serie de herramienats habilitadas. Y la salida de esos programas se manda de nuevo al modelo para seguir procesando.

Podemos hacer que el entorno de ejecución de comandos y programas de un agente sea un CONTENEDOR. De hecho es un cloud es la práctica habitual para aislar la ejecución y controlar los recursos que se utilizan. Controlo / cierro físicamente el entorno en el que el modelo de IA puede ejecutar programas... solo podrá acceder a las cosas que haya en ese entorno (contenedor).
Yo lo que hago es preparar un CONTENEDOR con todo lo necesario para que el agente pueda ejecutar sus programas de manera segura y controlada.
Lo que hacemos realmente es configurar lo que llamamos una IMAGEN de contenedor.. que es un molde.. una plantilla desde la cual se pueden crear contenedores. La imagen define qué software y configuraciones estarán disponibles dentro del contenedor cuando se ejecute.

## Qué es LINUX?

No es un Sistema Operativo. Es un kernel de SO.
Hay muchos S.O. que ejecutan el kernel Linux.

Redhat y Debian no son sistema Operativos. Son distribuciones de un Sistema Operativo llamado? GNU/Linux

Pero además de GNU/Linux, el kernel de linux se usa en muchos otros SO:
- Android
- Windows (Características de Windows > Activar el subsistema de Linux para Windows)

# Que era UNIX?
Un sistema operativo... de los Lab BELL de la americana de telco AT&T.

# Que es UNIX?
Hoy en día No es un sistema operativo... son 2 especificaciones: SUS & POSIX
Que desciben como montar un Sistema Operativo.
Y hay muchos sistemas operativos que cumplen con esas especificaciones:
- HP: HP-UX (Unix®)
- IBM: AIX (Unix®)
- ORACLE: Solaris (Unix®)
- APPLE: MacOS (Unix®)
Linux es un Sistema Operativo UNIX®? NO... ni se le busca! UNIX? Pregunta Linux? Ese quien es?

Cuando sale Linux, Linus se basa en esas especificaciones. No sabemos si cumple con ellas... nunca se certificó.
Hoy en día lleva una linea de desarrollo totalmente independiente.. De hecho las spec de Unix casi miran mas a Linux que Linux a las spec de Unix...

---

# Nota al margen:

Especialmente con los agentes hay mucho HUMO!
Y sobre todo con lo referido al DESARROLLO DE SOFTWARE!

Puedo cambiar a un desarrollador por un Agente de IA?
Van a acabar los Agentes de IA con los desarrolladores?

El desarrollo de software es una disciplina compleja.. no es solo crear programas. Y saber de lenguajes de programación, algoritmia, etc.
Ahí, los agentes de IA saben mucho más que cualquier desarrollador del mundo.

Pero desarrollar software es otra cosa! Un producto de software pr definición es un producto sujeto a CAMBIOS Y MANTENIMIENTO.
La clave no es hacer algo que funcione... ESO SE DA POR DESCONTADO (es lo que se centra un JUNIOR)


Hacer un coche que ande es algo especial? impactante? Impresionante? NO SE DA POR DESCONTADO
Si un coche no anda... directamente NO ES UN COCHE... será una escultura de hierro con ruedas!
Lo mismo pasa con un programa... si no funciona, no tienes un programa... tiene un documento de código con pretensiones!

Una vez que una empresa sube un programa a un entorno de producción, adquiere una hipoteca con ese código... Y DEBE ASEGURAR LA MANTENIBILIDAD Y LA CAPACIDAD DE EVOLUCIONAR DEL SOFTWARE.
Y le irá haciendo cambios QUE DE SEGURO LLEGARAN.. Y la empresa debe ser capaz de hacer esos cambios a futuro.
Si el producto no tiene una arquitectura adecuada.. aquello directamente irá degenerando hasta volverse imposible!
Y ESTO YA LO HEMOS VIVIDO!

El problema viene cuando construyo sistemas complejos.

Desarrollos / programas hay muchos.
- Script
- Comando
- App mobile
- Apl. de microservicios para controlar netflix
- Sistema operativo

----

Arquitectura orientada a eventos
Sistema de mensajería Pull o push
KAFKA o RABBIT
Cuando interea usar uno u otro