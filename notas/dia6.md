
IA = programa cque crea una computador.. y que algunas (especialmente las generativas) tienen comportamientos NO DETERMINISTAS.

El gran problema del NO DETERMINISMO Es que se complica todo mucho:
- Dar las reglas (requisitos). Estamos acostumbrados a trabajar on requisitos DETERMINISTAS!
- Pruebas

Por otro lado, no debería sorprendernos ni dificultarse tanto. Con los humanos hablamos ya así!
- No siempre seguimos reglas estrictas.
- A veces damos información incompleta.
- Aun así, conseguimos comunicarnos y entendernos.

Hay muchos problemas que:
- Por su naturaleza NO SON DETERMINISTAS
  > Contestar a un cliente. cada persona que contestase a un cliente sobre una reclamación que ha hecho escribiría de una forma diferente.
    Y ESTA BIEN!
- O pueden serlo.. pero no se explicarlos claramente
  > Qué consideramos datos sensibles.. NO LO SE EXPLICAR!
  > Si me pones el dato delante y el contexto adecuado, lo reconozco como sensible. Pero no se explicar por qué? No es que haya una lista cerrada de datos sensibles.

En estos problemas, Y HAY MUCHOS PROBLEMAS DE ESTOS, laos modelos de IA generativos (Especialmente los LLM) pueden ser muy útiles, porque:
- Pueden manejar información incompleta.
- Pueden adaptarse a situaciones no deterministas.
- Pueden aprender patrones complejos que no se pueden expresar fácilmente con reglas estrictas.

Y NO PODEMOS ESPERAR DE ELLOS LO MISMO QUE ESPERARIAMOS DE UN PROGRAMA TRADICIONAL!
Y no es malo.. si quiero algo que se comporte deforma 100% determinista -> MONTA UN PROGRAMA TRADICIONAL! Esto ya estaba inventado!

La gracia es que ahora puedo enfrentarme a otro tipo de problemas.
Principalmente a problemas, que antes no podía resolver de manera efectiva con programas tradicionales... simular comportamientos y razonamientos humanos complejos! <- POR DEFINICION SON NO DETERMINISTAS.

OJO!
No todas las IAs son NO DETERMINISTAS. Muchas IAs si lo son, especialmente aquellas de clasificación y predicción.

Pensad e uno de estos programas como si fueran (DE HECHO LO SON) funciones que antes esibíamos o nos gustaría poder haber escrito en sistemas informáticos tradicionales.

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
            LA MISMA IA siempre me devuelve el mismo NUMERO para los mismos datos de partida.
            UNA IA DE CLASIFICACION también se comporta de forma determinista... A los mismos datos de entrada siempre dará la misma clasificación.
            PERO UNA GENERATIVA no necesariamente se comporta de forma determinista... A los mismos datos de entrada puede generar resultados distintos cada vez. 


---

MENSAJE/RECLAMACION:
Malditos bastardos! No me habéis pagado la factura!

    NIVEL DE ENFADO DETECTADO: 0.75
    NIVEL DE ENFADO DETECTADO: 0.90
    En cualquier caso es una PREDICCION... El tio que ha escrito eso, quizás estaba partiendose el culo mientras lo escribia.. diciendo.. les voy a vacilar a estos... a ver si me pagan rápido y no estaba encabronado!

    Puedo usar un humano
    Puedo usar una IA
    Puedo usar los posos del té o del café.
    ES LO MISMO! JUGAR A SER ADIVINO!   
        No pasa nada! PURO NO DETERMINISMO!

Dos conceptos:
1. Si el problema es DETERMINISTA O NO                                  Con esos datos puedo tener una certeza absoluta sobre la solución?
2. Si la solución a ese problema concreto es DETERMINISTA O NO          Ante los mismo datos me comporto siempre igual?

---

Luego hay otro tema que complica más: AGENTE de IA

    Con IA mando un dato -> respuesta directa. ESTO ESTA GUAY PARA TAREAS CONCRETAS!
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

         dato -> Y la IA que hay dentreo del Agente de IA lo rumia... le da vueltas... toma decisiones intermedias -> finalmente genera una respuesta
                --------------------------------------------------------------------------------------------------
                Esto es muy complejo... Ya no es una tarea... es un PROCESO... que implica toma de decisiones más compleja
                Y POR SUPUESTO NO DETERMINISTA.

    Cómo atiende un humano una reclamación en una empresa... El trámite que le da.
    ES DETERMINISTA?
        La misma reclamación por distintos humanos se habría tramitado de la misma forma? NO
        Y las empresa tiene procedimientos de trabajo que indican como deben procesarse / gestionarse las reclamaciones? SI
        De que va a depender cómo se tramite la reclamación?
            - De la persona
            - De su experiencia
            - De si ha dormido bien
            - De si ha tomado allbran
            - De si ha discutido con la parienta o el pariente
            - O de si se lo ha poasado guay con la parienta o pariente antes de ir a trabajar.. un mañanero a tiempo!

---
Hemos visto piezas sueltas:
- Amazon polly - Locuciones
- Amazon transcribe 
- Amazon translate
- Amazon Comprehend
- Amazon bedrock

- Amazon Bedrock CoreAgents... Y esto es para montar programas DE LOS CHUNGOS!

Básicamente me toca escribir un PROCEDIMIENTO OPERATIVO, como el que montan las empresas para dar a sus empleado, explicando COMO TRAMITAR LAS RECLAMACIONES.
La diferencia:
- En lugar de un WORD, escribimos un markdown, mezclado con YAML (cabecera)
- No lo va a leer un humano... lo va a leer un programa (IA), que hace las veces del humano siguiendo el procedimiento.

Y evidentemente, ese procedimiento NO ES DETERMINISTA... si lo fuera NO CREO UN PROCEDIMIENTO OPERATIVO... que crearía? UN PROGRAMA TRADICIONAL!

    Todas las noches hay que sacar los datos nuevos de esta BBDD , transformarlos así y cargarlos allá!
        Escribo un procedimiento operativo en WORD para que un humano haga esto? NO... haría un programa
    
    En cambio, "cómo tramitar una reclamación en mi empresa?"... pues esto por desgracia NO SABEMOS o SABIAMOS montarlo con un programa...
    Y ponía a un humano, al que le daba un procedimiento operativo en WORD para que siguiera los pasos y tramitara la reclamación.
    Más o menos... los pasos erán un poco laxos.
...


Esos procedimientos los definimos en SKILLS.
Y tenemos muchos... para acometer una tarea:
    - Cómo debes hacer una traducción
    - Cómo debes hacer una locución
    - Cómo debes medir el nivel de enfado de una persona
    - Cómo debes ...
Está guay... porque las explico en ESPAÑOL
No esa como un programa tradicional, que lo explico en JAVA, PYTHON... que no son mis lenguajes maternos.

Otra cosa es la persona que pongo a trabajar... que puede ser más espabilida o menos espabilada.
    Y que me cuesta más contratar a una persona más espabilidad o a una persona menos espabilada en general... en un mundo ideal.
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
  La pregunta correcta cuál sería? Está persona me sirve para el trabajo que necesito realizar?
- Y cómo lo mido?
  Pues poniéndola a hacer el trabajo... y viendo el resultado a lo largo del tiempo... NO HAY OTRA! 
  Y habrá cosas que las haga bien
  Y otras que las haga mal
- Las que vea que hace mal muchas veces: Intentaré especificar mejor el PROCEDIMIENTO OPERATIVO correspondiente.
- Si ya veo que ni aún así... MIERDA! Quizás debería haber contratado a alguien más espabilado. (Al año me doy cuenta!)

CONTEXTO: El trabajo que la persona (humano) tiene encima de la mesa.
Papeles, postts, documentos, correos electrónicos... Todo lo que necesita para realizar su trabajo.

Puedo mantener el contexto y los procedimientos operativos y cambiar al humano? SI
Y Aquí igual.. puedo cambiar un modelo por otro.. y le mantengo los skills y el contexto.
O puedo cambiarle los skills (procedimientos).

Hay otra cosa que definimos en un agente: DESCRIPCION DEL PUESTO DE TRABAJO (OBJETIVO/MISION) y COMO ESPERO QUE SE COMPORTE. <- Reglas GENERALES -> AGENTS.md / agente.md / Petición del sistema
