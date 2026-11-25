# Repaso de conceptos clave ayer

# Herramientas con las que hablamos con IAs

Destacan herramientas tipo chat:
- Chatgpt
- Claude code
- Codex
- Copilot
- Gemini

Y cuando las usamos, aprendimos algo.
Lo que mandan estas herramientas a la IA (modelo) es lo que nosotros escribimos (PROMPT)? NO
Lo que la IA recibe lo llamamos: CONTEXTO

Dentro del contexto tenemos:
- PROMPT
- Historial de la conversación
- Información del entorno donde está corriendo la herramienta de chat
- Información del usuario
- Y otros... que no nosotros podemos controlar directamente

Parece quela IA aprende según hablamos con ella... pero en realidad qué es lo que ocurre?
Qué cada vez que hablamos está recibiendo más contexto.
CADA INTERACCION CON LA IA es independiente, pero en cada llamada se adjunta TODO lo que se ha hablado anteriormente como parte del contexto.
Por eso parece que la IA "recuerda" lo que le dijimos antes, lo que le fuimos corrigiendo, aunque en realidad solo está recibiendo todo el historial como contexto.

Y una evolución de esto son los agentes:

# Agente de IA

Un agente es una combinación de:
- Herramienta de comunicación
- Modelo de IA
- Contexto
- Entorno de ejecución de programas, donde la IA puede solicitar a la herramienta de comunicación que ejecute acciones o comandos.
Además la IA tiene capacidad para pedir a la herramienta de comunicación que le devuelva las salidas de las acciones o comandos que ha solicitado ejecutar y fuerce una nueva llamada al modelo (IA) con esa información, sin que el usuario humano intervenga.

Decíamos que esto cambia las reglas.

El agente decide lo que hace... para conseguir el objetivo que CREEMOS que le hemos pedido.. Aquí había problemas de interpretación, ya que el agente puede tomar decisiones autónomas basadas en el contexto y no necesariamente en la intención exacta del usuario:
> ASEGURATE DE QUE MI CODIGO NO TENGA ERRORES!
Te borro el código y ya no tiene errores.


---


> Ejemplo: Sistema de reclamaciones

Tengo un sistema que:
- Recibe emails de los usuarios con reclamaciones.
- Un tipo (tipa) lee los emails y hace un primer triage:
        - Si aquello merece la pena tramitarlo o no.
        - Caso que merezca la pena tramitarlo, mandarlo al dpto correspondiente.
- En el dpto correspondiente lo toma un agente (humano) y lo tramita... por ejemplo, una reclamación de una factura:
  - El agente (humano) mira en la BBDD de facturas para verificar los datos
  - Mira en la BBDD de contratos para verificar los datos del cliente y del contrato asociado a la reclamación.
  - Determina (CRITERIO) si la reclamación es válida y qué acción tomar:
    - Reembolso a cliente
    - Corrección de factura
    - Escalado a supervisión
    - Contestación del cliente

En un sistema tradicional todo eso está montado en base a reglas. IFs...

En ese sistema puedo automatizar TAREAS:
- Extraer del email la información relevante
- Generar un texto de respuesta para el cliente
- Asignar al dpto correspondiente
- Determinar si merece la pena tramitarlo
- Consultar a la BBDD
- Mandarle el email de vuelta al cliente

Las automatizo con programas. Pueden ser programas tradicionales creados por un humano... o IAs.
Donde me intereresaría usar unos y otros en esos ejemplos:
- Extraer del email la información relevante            IA (FORMATO NO DETERMINISTA)     GENERATIVA
- Generar un texto de respuesta para el cliente         IA (TEXTO NO DETERMINISTA)       GENERATIVA
- Asignar al dpto correspondiente                       PROGRAMA EXPERTO BASADO EN REGLAS: Aporta DETERMINISMO!
                                                            Aunque si las reglas son muy complejas: IA (TOMA DECISIONES NO DETERMINISTA)
                                                                                         CLASIFICACION
- Determinar si merece la pena tramitarlo               PROGRAMA EXPERTO BASADO EN REGLAS: Aporta DETERMINISMO!
                                                            Aunque si las reglas son muy complejas: IA (TOMA DECISIONES NO DETERMINISTA)
                                                                                         PREDICTIVA
- Consultar a la BBDD                                   QUERY TRISTE!   DETERMINISMO PURO
- Mandarle el email de vuelta al cliente                PROGRAMA CUTRE! DETERMINISMO PURO
- Determinar si la reclamación es válida y decidir sobre su trámite  PROGRAMA EXPERTO BASADO EN REGLAS: Aporta DETERMINISMO!
                                                            Aunque si las reglas son muy complejas: IA (TOMA DECISIONES NO DETERMINISTA)

Eso son tareas.
Esas tareas hay que orquestarlas para que el proceso completo funcione correctamente.
ESO ES OTRO PROGRAMA DE UN NIVEL SUPERIOR... con sus propios IFs y lógica para coordinar las tareas automatizadas.
- En casos sencillos pueo montarlo con un sistema experto: REGLAS 
  En casos más complejos puedo usar una IA... una IA que debe HACER MUCHAS COSAS , no una... orquestar muchos trabajos sueltos, no uno.
  Tomar decisiones al respecto de lo que debe hacerse o no hacerse. De qué tareas deben ejecutarse y en qué orden. Cuales me salto.
  Si algo encaja , si no encaja:                        AGENTE! REEMPLAZA AL HUMANO... no para una tarea, para un proceso!

Que haya un agente, no imlica que no deba haber en paralelo TAREAS AUTOMATIZADAS: DEBE HABERLAS!
De hecho en el mundo de los agentes, esas tareas que el agente puede realizar reciben un nombre: SKILLs: Habilidades
Y le daré reglas... NO DETERMINISTAS muchas de ellas... otras si...
Pero el hecho es que el agente TENDRA LIBERTAD DE ELECCION. si no quiero que la tenga: MONTO SISTEMA EXPERTO BASADO EN REGLAS!
Más barato y con comportamiento PREDECIBLE / DETERMINISTA... esto es lo que llevamos haciendo DECADAS.

Menchu, tiene un SKILL para generar facturas.
Menchu tiene un skill para leer mis emails.
Menchu tiene un skill para organizar mis citas en el calendario.

Menchu tiene unas directrices generales acerca de cómo me gusta que se trabaje y que cosas debe controlar en mi vida.
Y ella toma decisiones.


---

En el caso de las reclamaciones podría montar un gente que entra en funcionamiento cuando se recibe un email.
Y el controla el flujo de orquestacion de trbajos y toma decisiones, no expresadas con IFs.

El agente ( reemplaza al sistema/y al humanoo operador de reclamaciones). <- Lo he creado con otro AGENTE (que reemplaza al humano: PROGRAMADOR DE SOFTWARE)
Es otra forma de escribir el programa.

---

Hay que crear un programa que me ayude a EDITAR VIDEOS, desde videos en bruto.
El programa hará tareas!
- Transcribir un video a texto. IA (Whisper)
- Detectar frases repetidas, elegir entre repeticiones la mejor, corregir palabras mal transcritas en base al CONTEXTO.
  Esto lo podría hacer con reglas? NI DE BRONA... Ni una IA.
    Esto un AGENTE! 
        Ese agente Lee la transcripción, la revisa, decice si hay que unir, quitar, relee todo al final de nuevo.. lo deja niquelao. HACE LO QUE HARIA UN HUMANO!

Pero hay un programa PYTHON TRADICIONAL que llama a esas tareas.
Este programa de python tradicional ha sido creado a su vez por una agente de IA bajo mis directrices.
Y ese programa es un comando que ejecuto desde una terminal.. que tiene decenas de pametros.
Como usar es programa es complejo, por la cantidad de parametros que admite, tengo otro AGENTE DE IA usando ese programa.
---
Hay muchos usos de una IA....
Lo que vemos en este curso es a cómo integrar IAs/Agentes dentro de un sistema! ****
Otra cosa es un Agente usando un sistema
Otra cosa es un Agente creando un sistema
---

# Qué es Automatizar?

Crear una máquina o cambiar el comportamiento de una mediante programas para que haga algo que antes hacía un humano con sus manos.

AUTOAMTIZAR EL LAVADO DE LA ROPA (LAVADORA), incluso puedo cambiarle sos comportamientos media PROGRAMAS de lavado (prendas delicadas, frio...)

En el mundo IT, la máquina la tenemos: COMPUTADORA
Lo que hacemos es cambiar su comportamiento mediante programas.
En el mundo IT, automatizar = programar!

Dicho esto... la lavadora me permite automatizar una TAREA!
Pero me automatiza el PROCESO de lavar la ropa?

Un proceso consta de muchas tareas o subprocesos.
La lavadora automatiza el proceso de lavar la ropa? NO
Automatiza algunas tareas:
- mojar la ropa, echarle jaboncito por encima y frotar.
- escurrirla - centrifugado
- secado (si la lavadora tiene esa función)

Que tareas no automatiza?
- Llenar la lavadora
- Tender la ropa caso que sea neceario
- Vaciar la lavadora
- Seleccionar ropa, programa
- Darle al play!

Para automatizar un proceso, primero necesito automatizar todas las tareas que lo componen.
Una vez que puedo/tengo automatizadas todas esas tareas, puedo plantearme a automatizar el proceso completo.

Luego hay otro tema.. y es CUANDO DEBE EJECUTARSE EL PROCESO. TRIGGERS! Disparadores!
- Puede ser un CRON
- Puede ser un evento


> Ejemplo 2
Tengo una persiana, que subo y bajo con una cuerda.

Le cambio la cuerda por un motor.. y le pongo un botoncito. Qué acabo de automatizar? La tarea de subir y bajar que antes hacía a mano con la cuerdita.

Qué otras tareas hay en el proceso?
- Darle al play!

Y una cosa es tomar la decisión de darle (TRIGGER) y otra darle.

Luego tendremos el disparador: CUANDO SUBE Y BAJA

Puedo montar una centralita de control domótico en mi casa que mande la orden en automático al motor.(DARLE AL PLAY).
Luego habrá triggers:
- En base a la luz que haya fuera (sensor -> eventos)
- Cron: Todos los dias a las 8:00
  

---

Estoy haciendo un programa JAVA, PYTHON, JS, TS, C#.... da igual que hace un trabajo... de forma tradicional!

```pseudocodigo
var TEXTO_EMAIL_QUE_REPRESENTA_UNA_RECLAMACION =  # Lo sacaré de una consulta a mi servidor de emails

# por ejemplo, en esta variable tendré algo como:
# email: cliente@example.com
# asunto: Reclamación sobre el producto XYZ
# cuerpo: Hola, tengo un problema con el producto XYZ que compré recientemente.
# Me cago en todo.. me lo habeis mandado como el culo.. Viene roto..
# Y el paquete venía abierto
# Y me habeis cobrado el doble
# ....

# Estos datos debo sacarlos del TEXTO_EMAIL_QUE_REPRESENTA_UNA_RECLAMACION:
# La lógica para extraer datos del cuerpo del email NO ES EVIDENTE. No es representable por reglas fijas!
# Lugar de reglas fijas, llamo a una IA que me extraiga todos esos datos

?? QUE PONGO AQUI!


var NOMBRE_CLIENTE =
var EMAIL_CLIENTE  =
var DNI_CLIENTE    =
var MOTIVO_RECLAMACION =
# y así las variables que necesite.. en mi código
# para hacer algo con ellas:
# - Meterlas en una base de datos
# - Generar un texto para mandar un email a un cliente

var TEXTO_RESPUESTA = """
Estimado cliente $NOMBRE_CLIENTE,
Gracias por su reclamación. Hemos recibido su mensaje y estamos trabajando en ello.
Atentamente,
El equipo de soporte.
"""
# La lógica para generar la respuesta al cliente puede ir CODIFICADA CON REGLAS FIJAS, como arriba... pero queda una plantilla CUTRE y todos los clientes reciben el mismo mensaje PREFABRICADO!

# Y aquí en lugar de esa plantilla cutre, uso una IA para que me genere el texto del email

???? SEA COMO FUERE, al final MANDO JSON y RECIBO UN 
llamar al http via como sea en mi lenguaje de programación (puede ser una llamada via curl, librerías HTTP, SDK del cloud, etc.)
PERO SIEMPRE MANDO JSON Y RECIBO UN JSON

enviar_email(EMAIL_CLIENTE, TEXTO_RESPUESTA)
```


En el caso de este curso, lo que hacemos será usar IAs que están instaladas en los servidores de AWS.
Y Que me cobrarán pasta qcadvez que haga UNA LLAMADA. por cada llamada me cobran pasta!

Por cada vez que llamo en mi programa a ORACLE me cobran pasta? NO O SI!
Si la BBDD es mia (dentro de mi empresa) no me cobran pasta..
Aunque eso no significa que no tenga coste para la empresa:
- Licencia de Oracle
- Infraestructura (máquinas donde se ejecuta la base de datos)
- Redes
- Configuración de esas máquinas
- Licencia de SO de esa máquina
- Almacenamiento
- Contrato administardores de sistemas / redes / bbdd

ESTO ES MUCHA PASTA! Si la contamos.. ES MUCHA PASTA!

Y muchas EMPRESAS han decido pasar ya de este modelo de trabajo.. Y CONTRATAR LA BBDD A UN EXTERNO: LOS CLOUDS: AWS, Azure, Google Cloud, etc.
Les contrato una BBDD... y ellos la gestionan. La instalan. la mantienen... dan la infra... Y ME COBRAN POR EL USO.

Pero YO EMPRESA:
1. Dejo de pagar todo eso que pagaba antes
2. Además mi INVERSION INICIAL ES 0, solo pago por lo que uso.
3. Cuando quiera desenchufo sin penalizaciones ni indemnizaciones...
4. Me centro en lo mio.

Lo mismo pasa con las IAs.
Yo las puedo montar inhouse.. o contratarlas a un CLOUD. Y si las contrato a un CLOUD, me cobrarán por cada uso, igual que con la BBDD.


Cuando trabajo con un cloud, lo que haré será una llamada desde mi programa vía:
- HTTP                        Todo lenguaje permite hacer llamadas por HTTP y capturar respuestas.
- Cliente propio del cloud    Algunos clouds ofrecen clientes específicos que facilitan la interacción con sus servicios.
- SDK del cloud               Los clouds me dan librerias para algunos servicios para algunos lenguajes de programación, facilitando la integración con sus servicios.

Como más me interese.

Pero básicamente: 
- Cliente propio del cloud
- SDK del cloud
lo que hacen por debajo al final es: 
- Realizar una llamada HTTP al servicio del cloud.
- Capturar la respuesta.
- Devolverla a mi programa para que la procese.

En el caso de AWS:
https://translate.[region].amazonaws.com
JSON:
{
  "Text": "Texto a traducir",
  "SourceLanguageCode": "es",
  "TargetLanguageCode": "en"
}

Y en el caso de Google:
https://translation.googleapis.com/language/translate/v2
JSON:
{
  "q": "Texto a traducir",
  "source": "es",
  "target": "en",
  "format": "text"
}

Es más, si lo tengo inhouse:
- Tendré que instalar y configurar la IA en mis propios servidores.
- Monatre un microservicio HTTP YO para exponer esa IA
Y a nivel de código:
Realizar una llamada HTTP al microservicio que expone la IA.
https://mi-servidor-inhouse/mi-microservicio
{
    "texto_a_traducir": "Texto a traducir",
    "idioma_origen": "es",
    "idioma_destino": "en"
}


---

Amazon:
Amazon Translate: Traducciones basadas en IA de Amazon - RED NEURONAL.

Que necesitaba yo para usar este servicio, es decir, para disponer de traducciones:
- Credenciales de AWS
- Hacer una llamada al servicio:
  - Llamada https://translate.[region].amazonaws.com (curl, librerias específicas de cada lenguaje de programación)
  - Cliente propio del cloud
    $ aws translate text --text "Texto a traducir" --source-language-code "es" --target-language-code "en"
- JSON
  - Un texto de entrada
  - Idioma origen (auto)
  - Idioma salida
  - Que me quite insultos
  - Que hable formal
  - Que resuma
  - Que use vocabulario específico


Cuanto tiempo tardo en poder hacer que en MI SISTEMA DE RECLAMACIONES QUE TENGO MONTADO O QUE ESTOY MONTANDO, tenga traducciones de cosas?
Pocas horas, incluyendo pruebas.. y más.

De trabajo/horas desarrollo tener buenas traducciones en mi sistema: POCO/CASI ANDA
De pasta si me cuesta: 16€/1M palabras? RIDICULO!
Cuanto me costaría en la empresa el tener esto funcionando?
Solo la infra me cuesta miles de euros en servidores que tengo que pagar por adelantado... mas desarrollos, administradores de sistema,monitorizacion...

AMAZON USA SU PROPIO MODELO... su propia IA, entrenada por ellos...
Que hace falta para entrenar una IA?
DATOS.. Textos en un idioma y el equivalente en otro idioma.

---

Otro servicio de Amazon: TRANSCRIBE:

Coge un archivo de AUDIO: mp3, wav y otros formatos, y lo convierte en texto mediante IA.
Escucha el audio y genera texto

De donde ha sacado AMAZON DATOS COMO PARA ENTRENAR ESTE MODELO? 
> AUDIOLIBROS! Así millones de libros, con millones de frases.


---

Todo el trabajo va vía petciones http.
HTTP es un protocolo para comunicar sistemas.
Es el que usamos habitualmente para acceder a páginas web, a traves de un navegador, pero se usa también para comunicar sistemas.

Es un protoclo SINCRONO UNIDIRECCIONAL.
Esto significa que:
- SINCRONO:             El cliente hace la petición y espera la respuesta antes de continuar.
- UNIDIRECCIONAL:       La comunicación va en una sola dirección por cada petición (cliente -> servidor).

    Cliente HTTP            --> HTTP REQUEST ----------> SERVIDOR ----> HTTP RESPONSE ----> CLIENTE
    - Navegador de internet: CHROME                      (URL: dirección a la que le hago la petición)
    - APP, que tiene una librería para hacer llamadas http        https://translate.eu-west-1.amazonaws.com
    - Comandos: curl


Hay muchos protocolos que se usan en el mundo WEB:
WEBSOCKET: Protocolo para comunicación bidireccional ASINCRONA. Permite que el cliente y el servidor envíen mensajes en cualquier momento, sin necesidad de esperar una respuesta inmediata.Es

Esta es la forma ESTANDAR QUE HOY EN DIA USAMOS EN EL MUNDO PARA COMUNICAR SISTEMAS, especialmente todo lo que está en la WEB/INTERNET.

ESO SI: En el request (petición) le puedo mandar cosas. En nuestro caso un JSON con los datos que queremos traducir, el idioma de origen y el idioma de destino, parametros adicionales.
En el RESPONSE (respuesta) recibimos los datos que nos devuelve el servidor. En nuestro caso, el JSON con la traducción del texto, el idioma detectado, y cualquier otro parámetro adicional que hayamos solicitado.

---

Me llamo Laura García y vivo en Valencia. El 12 de noviembre di un parte a Mapfre por un golpe
en mi Seat León y todavía no me han contestado. Estoy hasta las pelotas del servicio, aunque
el perito fue muy amable. Mi teléfono es 612 345 678.

PROMPT:


Traduce al inglés el texto suministrado.
Debes genera únicamente un JSON con el formato:

{
  "traduccion": "<texto en inglés>",
  "idioma_original": "<idioma de origen>",
  "idioma_destino": "<idioma de destino>"
}

Además, debes identificar los datos personales presentes en el texto, como nombres, direcciones, fechas y números de teléfono.
Y los marcas con esta sintaxis:
<nombre>Laura García</nombre>
<direccion>Valencia</direccion>
<fecha>12 de noviembre</fecha>
<telefono>612 345 678</telefono>

Es muy importante ese trabajo.
Si hay palabras malsonantes o inapropiadas en el texto original, debes suavizarlas en la traducción.

No incluyas ningún otro texto fuera del JSON y las marcas de datos personales.

----

Temperatura y P y K valores:Imaginad este escrario en la traduccion:
>I'm very frustrated
          ----------

Habría muchas alternativas para "frustrated", como "upset", "annoyed" o "disappointed", dependiendo del contexto y del tono que queramos transmitir.

Estadísticamente, en base a los datos con los que se ha entrenado el modelo,
- frustrated:     0.3
- upset:          0.25
- annoyed:        0.2
- disappointed:   0.15
- other:          0.1

T = Temperatura es la libertad que le damos para elegir de entre esas palabras.
T = 1  # Con T = 1, el modelo tiene libertad completa para elegir entre las alternativas según las probabilidades.
T = 0  # Con T = 0, el modelo elegirá siempre la opción más probable según las estadísticas.
          MAS DETERMINISTA
          
P y K = De qué palabras debe elegir aleatoriamente el modelo.
P elige entre las palabras que acumulan la mayor probabilidad según las estadísticas.
 P = 0.5  # Con P = 0.5, el modelo elegirá aleatoriamente entre las palabras que acumulan la mayor probabilidad hasta alcanzar el 50%.    frustrated y upset serían las opciones posibles.

 K = Número de palabras entre las que debe elegir aleatoriamente el modelo.
 K = 3  # Con K = 3, el modelo elegirá aleatoriamente entre las 3 palabras con mayor probabilidad según las estadísticas.
  En nuestro caso: las 3 palabras con mayor probabilidad son "frustrated", "upset" y "annoyed".

---

Qué interesa más:
BEDROCK o TRANSLATE de AWS?
Hay 2 temas a valorar:
- PASTA!
- Lo que quiero conseguir.

Lo primero sería mirar la pasta.
TRANSLATE : 15€/1M de tokens
BEDROCK : Depende del modelo que uses...

Me vale con lo de translate: Posiblemente más barato y menos complicaciones
No me vale con lo de translate.. pues tendré que ir a BEDROCK. Y posiblemente más caro.

PERO DIGO: POSIBLEMENTE... Hay que mirar el caso de uso.
No es lo mismo mandar 1000 tokens para procesar un texto pdf de 20 páginas que tiene 20k tokens... Donde los 1k tokens son el 0.05 del total, que mandar 1000 tokens para un texto de 200 tokens, donde los 1k tokens multiplican el prompt por 5 veces.

Depende mucho del escenario de uso.