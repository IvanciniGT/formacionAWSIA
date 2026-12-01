Esto es un cambio depués del primer commit!

# Encabezado 1
## Encabezado 2
### Encabezado 3
#### Encabezado 4
##### Encabezado 5
###### Encabezado 6

Ahora puedo escribir texto, y sería texto normal
Mi texto puede incluir **negritas**, *cursiva* y ***negrita-cursiva***.

Otros estilos interesantes:  ~~tachado~~, `código en línea`.

## Listas:

### Listas no ordenadas:

- Elemento 1
- Elemento 2
  + Elemento 4
  + Elemento 5
    * Elemento 4
    * Elemento 5
- Elemento 3

### Listas ordenadas:

1. Primer elemento
   1. Primer elemento
   2. Segundo elemento
   3. Tercer elemento
      1. Primer elemento
      2. Segundo elemento
      3. Tercer elemento
2. Segundo elemento
3. Tercer elemento

### Listas de tareas

- [ ] Tarea 1
- [x] Tarea 2
- [ ] Tarea 3

### Tablas

| Columna 1         | Columna 2        | Columna 3      |
|-------------------|:----------------:|---------------:|
| Fila1-Celda1      | celda 2          | 33 **negrita** |
| Fila1-Celda1      | celda 2          | 33             |
| Fila1-Celda1      | celda 2          | 33 ~~tachado~~ |

### Enlaces

Para [ir a google](https://www.google.es) pulsa aquí.

### Imágenes

![texto-alternativo](https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTXDn8TUS0tGETiJzaq73sd55dvBWeIkyVO_4QQ-_9kyA&s=10)

### Citas

> Esta es una cita en Markdown.
>
> Puede abarcar varias líneas y se indica con el símbolo `>`.

### Código

```python
def hola_mundo():
    print("Hola, mundo")
```

```java
public class HolaMundo {
    public static void main(String[] args) {
        System.out.println("Hola, mundo");
    }
}
```

```cobol
       IDENTIFICATION DIVISION.
       PROGRAM-ID. HOLA-MUNDO.
       PROCEDURE DIVISION.
           DISPLAY "Hola, mundo".
           STOP RUN.
```

### GRAFICOS

Usando un lenguaje llamado MERMAID! (sirena) podemos ESCRIBIR gráficos.

```mermaid
pie
    title Distribución de tareas
    "Tarea 1" : 40
    "Tarea 2" : 30
    "Tarea 3" : 30
```

```mermaid
graph TD
    A[Tarea 1] --> B[Tarea 2]
    B --> C[Tarea 3]
```

---

Un diagrama de estados: el ciclo de vida de un agente de IA atendiendo una petición.
Tiene estados compuestos (un estado con estados dentro), decisiones y notas.

```mermaid
stateDiagram-v2
    direction BT

    [*] --> Esperando
    Esperando --> Razonando : llega una petición

    state Razonando {
        [*] --> LeyendoContexto
        LeyendoContexto --> Planificando
        Planificando --> [*]
    }

    state hace_falta_herramienta <<choice>>
    Razonando --> hace_falta_herramienta
    hace_falta_herramienta --> UsandoHerramienta : necesita datos
    hace_falta_herramienta --> Respondiendo : ya sabe la respuesta

    state UsandoHerramienta {
        [*] --> PidiendoPermiso
        PidiendoPermiso --> Ejecutando : permitido
        PidiendoPermiso --> Denegada : rechazado
        Ejecutando --> [*]
        Denegada --> [*]
    }

    UsandoHerramienta --> Razonando : resultado de la herramienta
    UsandoHerramienta --> Fallido : error o límite de pasos
    Fallido --> Esperando : reintentar
    Fallido --> [*] : abandonar

    Respondiendo --> Esperando : otra pregunta
    Respondiendo --> [*] : fin de la conversación

    note right of Razonando
        El modelo no ejecuta nada:
        solo decide el siguiente paso.
    end note

    note left of Fallido
        Sin límite de pasos el bucle
        puede no acabar nunca.
    end note
```