
IA = programa que crea un computador.. y que algunas (especialmente las generativas) tienen comportamientos NO DETERMINISTAS.

El gran problema del NO DETERMINISMO es que se complica todo mucho:
- Dar las reglas (requisitos). Estamos acostumbrados a trabajar con requisitos DETERMINISTAS!
- Pruebas

Por otro lado, no debería sorprendernos ni dificultarnos tanto. Con los humanos hablamos ya así!
- No siempre seguimos reglas estrictas.
- A veces damos información incompleta.
- Aun así, conseguimos comunicarnos y entendernos.

Hay muchos problemas que:
- Por su naturaleza NO SON DETERMINISTAS
  > Contestar a un cliente. Cada persona que contestase a un cliente sobre una reclamación que ha hecho escribiría de una forma diferente.
    Y ESTÁ BIEN!
- O pueden serlo.. pero no sé explicarlos claramente
  > Qué consideramos datos sensibles.. NO LO SÉ EXPLICAR!
  > Si me pones el dato delante y el contexto adecuado, lo reconozco como sensible. Pero no sé explicar por qué. No es que haya una lista cerrada de datos sensibles.

En estos problemas, Y HAY MUCHOS PROBLEMAS DE ESTOS, los modelos de IA generativos (especialmente los LLM) pueden ser muy útiles, porque:
- Pueden manejar información incompleta.
- Pueden adaptarse a situaciones no deterministas.
- Pueden aprender patrones complejos que no se pueden expresar fácilmente con reglas estrictas.

Y NO PODEMOS ESPERAR DE ELLOS LO MISMO QUE ESPERARÍAMOS DE UN PROGRAMA TRADICIONAL!
Y no es malo.. si quiero algo que se comporte de forma 100% determinista -> MONTA UN PROGRAMA TRADICIONAL! Esto ya estaba inventado!

La gracia es que ahora puedo enfrentarme a otro tipo de problemas.
Principalmente a problemas que antes no podía resolver de manera efectiva con programas tradicionales... simular comportamientos y razonamientos humanos complejos! <- POR DEFINICIÓN SON NO DETERMINISTAS.

OJO!
No todas las IAs son NO DETERMINISTAS. Muchas IAs si lo son, especialmente aquellas de clasificación y predicción.

Pensad en uno de estos programas como si fueran (DE HECHO LO SON) funciones que antes escribíamos o nos gustaría poder haber escrito en sistemas informáticos tradicionales.

    funcion sumar2Numeros(a, b):
        return a + b;

    funcion traducir(texto, idioma_destino) -> texto_traducido   (podría estar escrita en JAVA, PYTHON, C++, etc.)
        NPI... es lo que hacemos con una IA.. dejar a un computador que cree él esta función.
            IA GENERATIVA (la traducción no siempre va a ser la misma para el mismo texto...)
                           Y no pasa nada... 2 humanos traductores posiblemente traduzcan de manera diferente también.
    
    Servicio que ofrece Amazon (Amazon Translate)
    funcion traducir(texto, idioma_destino):
        hago una llamada http a la API de Amazon Translate
        retorno el texto traducido

    ```java
    // Ejemplo de cómo se podría implementar la función traducir usando Amazon Translate en Java
    public String traducir(String texto, String idiomaDestino) {
       HttpClient client = HttpClient.newHttpClient();
       HttpRequest request = HttpRequest.newBuilder()
           .uri(URI.create("https://translate.amazonaws.com/translate?text=" + texto + "&target=" + idiomaDestino))
           .build();
       HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
       return response.body();
    }
    ```

    ```js   
    // Ejemplo de cómo se podría implementar la función traducir usando Amazon Translate en JavaScript
    async function traducir(texto, idiomaDestino) {
        const response = await fetch(`https://translate.amazonaws.com/translate?text=${texto}&target=${idiomaDestino}`);
        const textoTraducido = await response.text();
        return textoTraducido;
    }
    ```

    funcion locutar(texto, idioma_destino) -> audio (archivo mp3)
            IA GENERATIVA (la locución no siempre va a ser la misma para el mismo texto...)
                           Y no pasa nada... 2 humanos locutores posiblemente lo harían de manera diferente también.

    funcion responderCliente(datos del cliente) -> respuesta
            IA GENERATIVA (la respuesta no siempre va a ser la misma para los mismos datos del cliente...)
                           Y no pasa nada... 2 humanos atendiendo al mismo cliente posiblemente responderían de manera diferente también.
    
    funcion determinarNivelEnfado(texto) -> sentimiento
            IA PREDICTIVA me da un numerito que representa el nivel de enfado detectado.
            Cuidado... el nivel de enfado detectado por esa IA... otra IA detectará otro nivel de enfado!
            Igual que un humano que intenta adivinar el nivel de enfado de otra persona, daría una estimación/predicción distinta a la de otro humano.
            LA MISMA IA siempre me devuelve el mismo NÚMERO para los mismos datos de partida.
            UNA IA DE CLASIFICACIÓN también se comporta de forma determinista... A los mismos datos de entrada siempre dará la misma clasificación.
            PERO UNA GENERATIVA no necesariamente se comporta de forma determinista... A los mismos datos de entrada puede generar resultados distintos cada vez. 


---

MENSAJE/RECLAMACIÓN:
Malditos bastardos! No me habéis pagado la factura!

    NIVEL DE ENFADO DETECTADO: 0.75
    NIVEL DE ENFADO DETECTADO: 0.90
    En cualquier caso es una PREDICCIÓN... El tío que ha escrito eso, quizás estaba partiéndose el culo mientras lo escribía.. diciendo.. les voy a vacilar a estos... a ver si me pagan rápido, y no estaba encabronado!

    Puedo usar un humano
    Puedo usar una IA
    Puedo usar los posos del té o del café.
    ES LO MISMO! JUGAR A SER ADIVINO!   
        No pasa nada! PURO NO DETERMINISMO!

Dos conceptos:
1. Si el problema es DETERMINISTA O NO                                  Con esos datos puedo tener una certeza absoluta sobre la solución?
2. Si la solución a ese problema concreto es DETERMINISTA O NO          Ante los mismos datos me comporto siempre igual?

---

Luego hay otro tema que complica más: AGENTE de IA

    Con IA mando un dato -> respuesta directa. ESTO ESTÁ GUAY PARA TAREAS CONCRETAS!
        Dentro de todo... lo que hace el programa por dentro está muy acotado... no tengo npi de lo que hace... pero está acotado.
            traducción
            locución
            escribir un mensaje
            responder a un cliente
            clasificación de imágenes
            predicción nivel de enfado
            determinar el idioma en el que está escrito un texto
    Con un AGENTE de IA
         dato -/-> respuesta directa 

         dato -> Y la IA que hay dentro del Agente de IA lo rumia... le da vueltas... toma decisiones intermedias -> finalmente genera una respuesta
                --------------------------------------------------------------------------------------------------
                Esto es muy complejo... Ya no es una tarea... es un PROCESO... que implica toma de decisiones más compleja
                Y POR SUPUESTO NO DETERMINISTA.

    Cómo atiende un humano una reclamación en una empresa... El trámite que le da.
    ES DETERMINISTA?
        La misma reclamación por distintos humanos se habría tramitado de la misma forma? NO
        Y la empresa tiene procedimientos de trabajo que indican cómo deben procesarse / gestionarse las reclamaciones? SÍ
        De qué va a depender cómo se tramite la reclamación?
            - De la persona
            - De su experiencia
            - De si ha dormido bien
            - De si ha tomado All-Bran
            - De si ha discutido con la parienta o el pariente
            - O de si se lo ha pasado guay con la parienta o pariente antes de ir a trabajar.. un mañanero a tiempo!

---
Hemos visto piezas sueltas:
- Amazon Polly - Locuciones
- Amazon Transcribe 
- Amazon Translate
- Amazon Comprehend
- Amazon Bedrock

- Amazon Bedrock AgentCore... Y esto es para montar programas DE LOS CHUNGOS!

Básicamente me toca escribir un PROCEDIMIENTO OPERATIVO, como el que montan las empresas para dar a sus empleados, explicando CÓMO TRAMITAR LAS RECLAMACIONES.
La diferencia:
- En lugar de un WORD, escribimos un markdown, mezclado con YAML (cabecera)
- No lo va a leer un humano... lo va a leer un programa (IA), que hace las veces del humano siguiendo el procedimiento.

Y evidentemente, ese procedimiento NO ES DETERMINISTA... si lo fuera NO CREO UN PROCEDIMIENTO OPERATIVO... qué crearía? UN PROGRAMA TRADICIONAL!

    Todas las noches hay que sacar los datos nuevos de esta BBDD, transformarlos así y cargarlos allá!
        Escribo un procedimiento operativo en WORD para que un humano haga esto? NO... haría un programa
    
    En cambio, "cómo tramitar una reclamación en mi empresa?"... pues esto por desgracia NO SABEMOS o SABÍAMOS montarlo con un programa...
    Y ponía a un humano, al que le daba un procedimiento operativo en WORD para que siguiera los pasos y tramitara la reclamación.
    Más o menos... los pasos eran un poco laxos.
...


Esos procedimientos los definimos en SKILLS.
Y tenemos muchos... para acometer una tarea:
    - Cómo debes hacer una traducción
    - Cómo debes hacer una locución
    - Cómo debes medir el nivel de enfado de una persona
    - Cómo debes ...
Está guay... porque las explico en ESPAÑOL
No es como un programa tradicional, que lo explico en JAVA, PYTHON... que no son mis lenguajes maternos.

Otra cosa es la persona que pongo a trabajar... que puede ser más espabilada o menos espabilada.
    Y que me cuesta más contratar a una persona más espabilada o a una persona menos espabilada en general... en un mundo ideal.
  - Al menos espabilado le pago menos €€€€
  - Y al más espabilado le pago más €€€€€€
Y ojo que los 2 (el espabilao y el no espabilao) van a seguir LOS MISMOS PROCEDIMIENTOS OPERATIVOS.
  Aquí (en el agente), qué es la persona?   MODELO DE AGENTE
    Haiku:  Poco espabilao                  Barato
    Sonnet: Más espabilao                   Medio
    Opus:   Mucho más espabilao             Caro

Y cuál cojo? Y el procedimiento está bien desarrollado? Y cómo mido el error?
DE NINGUNA FORMA!

O de formas complejas y SUBJETIVAS. Nos gusta poco la incertidumbre... AL PROGRAMAR.. en la vida diaria estamos acostumbrados a esto!
- Cómo sé si la persona que contrato es la mejor? Lo cierto es que ni me hago la pregunta...
  La pregunta correcta cuál sería? Esta persona me sirve para el trabajo que necesito realizar?
- Y cómo lo mido?
  Pues poniéndola a hacer el trabajo... y viendo el resultado a lo largo del tiempo... NO HAY OTRA! 
  Y habrá cosas que las haga bien
  Y otras que las haga mal
- Las que vea que hace mal muchas veces: Intentaré especificar mejor el PROCEDIMIENTO OPERATIVO correspondiente.
- Si ya veo que ni aun así... MIERDA! Quizás debería haber contratado a alguien más espabilado. (Al año me doy cuenta!)

CONTEXTO: El trabajo que la persona (humano) tiene encima de la mesa.
Papeles, pósits, documentos, correos electrónicos... Todo lo que necesita para realizar su trabajo.

Puedo mantener el contexto y los procedimientos operativos y cambiar al humano? SÍ
Y aquí igual.. puedo cambiar un modelo por otro.. y le mantengo los skills y el contexto.
O puedo cambiarle los skills (procedimientos).

Hay otra cosa que definimos en un agente: DESCRIPCIÓN DEL PUESTO DE TRABAJO (OBJETIVO/MISIÓN) y CÓMO ESPERO QUE SE COMPORTE. <- Reglas GENERALES -> AGENTS.md / agente.md / Petición del sistema


---

Hola Laura, le escribimos de su aseguradora para informarle de que hemos abierto el parte correspondiente al siniestro del 30 de noviembre con el vehículo matrícula 1234 ABC. En los próximos 5 días laborables un perito se pondrá en contacto con usted para continuar con la gestión. Quedamos a su disposición para cualquier consulta que necesite.

Hola Laura, le escribimos de su aseguradora para informarle de que hemos abierto el parte correspondiente al siniestro del 30 de noviembre con el vehículo matrícula 1234 ABC. En los próximos 5 días laborables un perito se pondrá en contacto con usted para continuar con el proceso. Quedamos a su disposición para cualquier consulta que pueda tener.

Hola Laura, le informamos de que hemos abierto el parte del siniestro correspondiente a su vehículo con matrícula 1234 ABC por el suceso ocurrido el 30 de noviembre. En los próximos 5 días laborables un perito se pondrá en contacto con usted para continuar con el proceso. Quedamos a su disposición para cualquier consulta que pueda tener.

---

SESIÓN

AGENTE humano
   Modelo
   Skills                   \
   Instrucción de sistema   /
   Parámetros
   Contexto <- Es por sesión


Con el mismo agente puedo tener 25 sesiones!
Como 25 chats en paralelo.
En cada chat existe un CONTEXTO!

YO Y MI CONVERSACIÓN CON LUIS
Abro un chat en mi banco... para soporte de cliente...
Y me dicen.. comunicándole con un agente!
 Hola soy Luis.. qué necesitas?
    No sé cómo hacer no sé qué
    Y me lo explica....


MENCHU Y SU CONVERSACIÓN CON LUIS
Pero en paralelo, otra persona puede contactar con el mismo banco:
Y le dicen.. comunicándole con un agente!

 Hola soy Luis.. qué necesitas?
    No sé cómo hacer no sé qué
    Y me lo explica....

Nuestro AGENTE de IA puede tener 20 conversaciones en paralelo... o 200.000
Cada conversación es una SESIÓN... Y en cada SESIÓN, nuestro agente tiene su propio CONTEXTO!

---

Para qué servían las skills? Qué se hace con las skills? Qué hace la herramienta de agente con las skills?
La herramienta INYECTA esas skills dónde? EN EL CONTEXTO... de hecho... pone las skills completas? SOLO PONE LAS CABECERAS!
Si la IA al recibir el contexto quiere los detalles de una skill, entonces la IA puede solicitarlos explícitamente, y la herramienta inyecta el resto del fichero solicitado por la IA

El prompt de sistema y las cabeceras de skills se inyectan al contexto CUANDO SE CREA LA SESIÓN
Si sigo hablando.... en la misma sesión, esos datos se vuelven a cargar en el contexto? NO
El contexto va creciendo... se le van añadiendo cosas nuevas: el cuerpo de las skills que se piden... la salida de comandos que se ejecutan.

El contexto es como un DOSIER de la conversación que se va manteniendo...
Y ese dosier no se RECONSTRUYE CADA VEZ... Es como una carpeta a la que voy ANEXANDO MÁS Y MÁS HOJAS al final...

Cada conversación que se tiene con el agente tiene su propio CONTEXTO (DOSIER).. y es lo que llamamos una SESIÓN

Y yo puedo tener 200 sesiones en paralelo, cada una con su propio contexto independiente.


LA HERRAMIENTA ES LA QUE GENERA EL CONTEXTO... y puede meter lo que le venga en gana.
Unas herramientas meten unas cosas y otras herramientas meten otras.

ChatGPT suele meter en el contexto, al crear un nuevo chat, un resumen de los últimos temas que se han hablado.
Y además el modelo tiene capacidad de pedir a ChatGPT que vaya a un chat anterior, extraiga información detallada y la inyecte en el contexto de la nueva conversación.

AGENTE
                            Instrucciones (SKILL, agents.md,...)
                            PROMPT
                             v    
    HERRAMIENTA (va modificando(creciendo) el contexto en cada iteración)
      v                      ^
      contexto              puede solicitar a la herramienta que ejecute cosas: comando,
      v                      |     cargar una skill completa, cargar datos de conversaciones pasadas
    MODELO ------------------+
    

---

Una vez montado el agente (que en esa pantalla SOLO LO ESTAMOS PROBANDO), lo que querré es que ese agente sea llamado por un programa externo.


Puedo montar un programa que MONITORICE un número de WhatsApp,
1. Cuando llegue un whatsapp, genere un archivo llamado mensaje.txt con el contenido del whatsapp
2. Genere un archivo meta.json con la información del remitente -teléfono- y la hora del mensaje
3. Asigne un IDENTIFICADOR AL CASO (por ejemplo, wa-019284)
4. Copie esos archivos en un bucket de S3, dentro de la carpeta /entrada/wa-019284
5. Haga una llamada a la API del agente (por http), mandando el mensaje: "PROCESA EL CASO: WA-019284"
         ^^^ ESTO LO ESTAMOS HACIENDO A MANUBRIO. ... igual que 1,2,3,4
             Yo he metido en esa carpeta compartida (BUCKET) los mensajes
6. Que lea el archivo respuesta.json de la carpeta /salidas/wa-019284
7. Y lo mande al whatsapp de la persona

Y AQUÍ NO HAY EN MEDIO NI UN HUMANO!

---

Menchu usa un modelo Opus 5.5 (es un modelo de frontera! muy avanzado y capaz de manejar contextos complejos y CARO!)
Pero yo traduzco 5 mensajes al día
Mando 3 whatsapps al día
Y me revisa 30 coreos al día...
Por mucho que quiera gastar... no es tanto.

Opus sabe traducir PERFECTO... mejor que nadie.
Cuesta mucho dinero traducir con Opus...
Pued usar un modelo mucho más barato para tareas menos críticas como es traducir.

---

La cuenta es.. cuantas horas de seres humanos que cobran un sueldo de cojones me voy a ahorrar al montar el agente.
Cómo de bien quedo con mis clientes al ofrecerles cierta funcionalidad.
    Coste de desarrollo + COSTE DE OPERACION


Salario de una persona que haga eso: 1 hora? poco
Computadora de esa persona
SS
Formación
Guardar dinero para indemnizaciones
Mesa, 
electricidad
Cascos
...

Extraer los datos de un pdf                         IA
Resumir un texto                                    IA
Traducir un mensaje                                 IA
Dar la prioridad a algo (clasificar)                IA
Identificar cosas en una foto                       IA
Generar un mensaje escrito o hablado                IA

BEDROCK
modelos que cuestan 0.5€ / 1 Mtokens
modelos que cuestan 40€ / 1 Mtokens


---

AWS:

Análisis de fotos:
    - Verificar si hay accidente / daños
    - Extraer matrícula del vehículo
Transcribir audios recibidos por whatsapp
Locutar audios si me mandaron audio originalmente
    -> Tocar la de coordinacion

---

Dentro de VSCode o similar (Cursor, Codex)
Empezar a crearos y a usar agentes!
Lo importante no es tanto tener muchos agentes!
Si no muchas skills!
    Esto necesita una cuenta con alguien que ofrezca modelos de IA.
        Claude Code             FREE    18€/mes
        Github copilot          FREE

