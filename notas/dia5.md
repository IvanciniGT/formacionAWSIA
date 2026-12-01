# Montemos un agente

Somos una empresa de coches y nos llegan solicitudes de partes de seguros de coche.
Vamos a habilitar un número de whatsapp para recibir estas solicitudes.
- Pueden llegar por texto
- Pueden llegar por audio
- Pueden incluir imágenes

Nosotros NO VAMOS A HACER LA INTEGRACION CON WHATSAPP... la habrá hecho alguien.
A nosotros nos llega:
  Un archivo con la hora de la comuniación + teléfono del cliente
  Un archivo de texto con el mensaje escrito (si lo hay)
  Un archivo de audio con la mensaje en audio (si la hay)
  Uno o varios archivos de imagen (si los hay)

Hay que hacer muchas tareas:

- Extraer información del mensaje que llega: texto, audio e imágenes.
  - Vehículo: Matrícula
  - Descripción de daños
  - Descripción del suceso
  - Fecha del suceso
  - Nombre del asegurado/cliente
  - Telefono
  - Idioma en el que me contactan.
  - Nivel de enfado del cliente

Esos datos quizás no todos nos los dan en esos archivos... pero... también tenemos nuestra BBDD de clientes:
- Nombre cliente
- Matrícula vehículo
- Teléfono
- Poliza : A terceros, A todo riesgo , A todo riesgo con franquicia (CANTIDAD DE FRANQUICIA)

He de contrastar unos datos con otros. Si hay discrepancias que sean relevantes, informar y parar el trámite.
- Una persona no puede reclamar por un vehículo que no es suyo
- Pero si puede escribirme desde otro teléfono que no es el que tengo registrado?? Aunque me mosqueo.. y quizás solicite confirmación adicional.

- Necesito entender el mensaje escrito (si lo hay)
- Necesito entender el mensaje de audio (si lo hay)
- Necesito entender el contenido de las imágenes (si lo hay)
- Y extraer información... en un idioma UNIFICADO!
- Decidir que hacemos:
  - Si aceptamos e iniciamos parte
  - Si necesitamos solicitar información adicional
  - Si rechazamos el trámite por discrepancias o falta de información
  - Si escalamos si el cliente está muy enfadado
- Generaremos un mensaje de respuesta en el idioma / formato (canal) con el que nos contactó.

Servicios que vais a utilizar? REALMENTE LOS USARÁ EL AGENTE!
- Polly        Para generar mensajes hablados en el idioma adecuado... si es que me contactan por audio.
- Rekognition  Para analizar el contenido de las imágenes y extraer información relevante.
- Transcribe   Para convertir mensajes de audio en texto y poder analizarlos.
- Translate    Para traducir mensajes a un idioma unificado y poder analizarlos. 
               Y para componer el mensaje de vuelta en el idioma adecuado.
- Comprehend   Para analizar el texto y extraer información relevante como sentimientos.
- Bedrock      Extraer información relevante de los mensajes en texto y unificarla en un formato estructurado.
- Bedrock CoreAgents  Para crear un agente que haga TODAS ESTAS TAREAS.. bueno.. las necesarias en cada caso.


- Vamos a crear un bucket de S3 para almacenar todos los archivos que nos lleguen desde WhatsApp: texto, audio e imágenes.
  Y ahí generaremos también los archivos de salida / procesados / respuestas / informes para cargar en nuestras BBDD

Para cada tarea simple, necesitamos un skill.

YO NO EMPEZARIA POR MONTAR TODO!
Montaría un PRODUCTO MINIMO VIABLE (MVP) que haga lo esencial: recibir mensajes (texto español), analizarlos y generar una respuesta básica.
Una vez tengamos este MVP funcionando, podremos ir añadiendo funcionalidades adicionales como el análisis de audio, imágenes y la integración completa con todos los servicios mencionados.

Lo primero: Cómo le vamos a hacer llegar a AWS BEDROCK CORE AGENTS los skills?
-> REPOSITORIO DE GIT


---

PREGUNTA: QUE TAL VAMOS CON GIT?

En GIT el concepto clave es el de COMMIT.
- un COMMIT en GIT:                                     UN BACKUP COMPLETO DE MI PROYECTO EN UN MOMENTO DADO DEL TIEMPO +metadatos
                                                        NO ES UN PAQUETE DE CAMBIOS

Los commits se crean en secuencia:
    C1 -> C2 -> C3

    Todo commit (BACKUPS/SNAPSHOT/FOTO) tiene un commit padre, del que viene.
    Asociado a un commit pongo un mensaje descriptivo que explique LOS CAMBIOS que he hecho con respecto al anterior.

Metadatos asociados a un commit:
- Autor del commit
- Fecha y hora del commit
- Mensaje descriptivo
- Referencia al commit padre (si existe)

El tema, y es lo que diferencia un SCM como git de un sistema de backups, es que puedo tener varias lineas de tiempo de evolucion paralelas entre si de mi proyecto: BRANCHES: RAMAS
Una rama es una linea de evolucion temporal de mi proyecto, paralela a otras lineas de tiempo.
    
    PROYECTO VERSION 1 ----> IVAN -> C1 -> C2
                       ----> MENCHU -> C3 -> C4

Los commit se guardan asociados a RAMAS... y las ramas se guardan en un REPOSITORIO.
REPOSITORIO = CONJUNTO DE RAMAS Y COMMITS QUE REPRESENTAN EL HISTORIAL COMPLETO DE UN PROYECTO.

Cada persona que interviene en un proyecto TIENE SU REPO LOCAL!
Cuando quiero compartir mis commits / RAMAS con otros, copio mis RAMAS a un REPOSITORIO REMOTO.
Es un repositorio que está en un servidor accesible por red.
Normalmente las empresas tiene sus propios servidores con repositorios remotos de git.
Algunas prefieren contratarlos a empresas, como GITHUB, GITLAB, BITBUCKET.

GITHUB (Microsoft) es un servicio de alojamiento de repositorios remotos de git, accesibles desde internet.

    MiPc                                                                        GITHUB
    --------                                                                ----------------                    
    REPO                                                                      REPO REMOTO
        main -> C1 ->C2      ---- copiarla -------->                           main -> C1 -> C2     <---- AWS BEDROCK CORE AGENTS


# LOS TRES ARBOLES DE GIT
    
    Realmente un commit no es BOTON DERECHO, comprimir en ZIP de la carpeta de mi proyecto.
    Un commit es BOTON DERECHO , comprimir en ZIP de una carpeta paralela a la carpeta de mi proyeco: AREA DE STAGING (AREA DE PREPARACION)

                                        AREA DE STAGING
    Mi carpeta en mi máquina        Otra carpeta en mi máquina (que no veo)                  REPO local         REPO REMOTO
                                                                                                       git push  
    archivos           ------------------>     archivos                   ------------------>    RAMA -------->
                        git add <archivo>                               git commit -m "mensaje" 
    (working directory)                     (staging area)                                (repository)

---


git init          # Inicializa un repo local de git en vuestra carpeta (Crea una carpeta .git)
git add :/        # Copiar los ficheros de nuestra carpeta al área de staging

git config user.name "Iván Osuna"
git config user.email "ivan.osuna.ayuste@gmail.com"
git config --local --list 

git commit -m "Alta del agente"     # Generamos commit (BACKUP)
git branch -M main                  # Crear una rama nueva llamada main (Renombrar la rama actual a main)
git remote add origin https://github.com/IvanciniGT/agenteAWS.git    # Vincular el remoto de github a mi repo local
git push -u origin main    # Copiar mi rama main al repositorio remoto en GitHub.  


---


skill: traducir
skill: medir-enfado

skill: obtener datos de un caso         <<<< Leer los ficheros
skill: extrar-datos-de-un-texto         LO HAREMOS CON EL PROPIO AGENTE sin herramienats externas

skill: componer-mensaje-de-respuesta    Lo haremos con BEDROCK.. y un modelo claude: sonnet
skill: coordinar todo el trabajo (PROCESO COMPLETO)   Explicaciones.. no hay IA a parte (PROPIO AGENTE)

skill: guardar los datos de un caso     <<<< 
