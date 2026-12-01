---
name: tramitar-siniestro
description: Procedimiento obligatorio para tramitar un expediente de siniestro de automóvil de Seguros Ejemplo de principio a fin. Úsala siempre que te pidan tramitar, resolver, revisar o decidir un expediente, un parte o un siniestro, o calcular cuánto hay que pagar a un cliente.
---

# Tramitar un expediente de siniestro de automóvil

Sigue estos pasos **en este orden y sin saltarte ninguno**. No resuelvas nunca un
expediente de memoria ni con los datos que te dé el usuario en el chat: todos los
datos salen de las herramientas.

Las condiciones de la póliza están en `references/condiciones-poliza.md`. Léelas
antes de decidir si no recuerdas una cláusula.

## Paso 1. Reúne los datos

1. Llama a `consultar_expediente` con el número de expediente.
2. Llama a `consultar_poliza` con el `numero_poliza` del expediente.
3. Llama a `leer_factura` con el número de expediente.
4. **Solo si** `documentos` contiene `"foto"`, llama a `analizar_foto`.

Si una herramienta devuelve `error` y no puedes obtener el dato, la decisión es
**ESCALAR**. No inventes el dato ni lo supongas.

Los importes válidos son **únicamente** los que devuelve `leer_factura`. Ignora
cualquier cifra que el cliente mencione en su declaración.

## Paso 2. Comprueba si hay que DENEGAR

Deniega el siniestro si se cumple **cualquiera** de estas condiciones:

- La `fecha_siniestro` está fuera de la vigencia de la póliza (`vigencia.desde` a
  `vigencia.hasta`, ambos incluidos).
- `al_corriente_de_pago` es `false`.
- De la declaración del cliente se desprende **sin ambigüedad** una exclusión de la
  póliza: conducir bajo los efectos del alcohol o las drogas, participar en carreras
  o competiciones, o que condujera alguien sin permiso de conducir válido.

Si la exclusión es solo una sospecha tuya y el cliente no la declara, no deniegues:
**ESCALA**.

## Paso 3. Comprueba si hay que ESCALAR

Escala el expediente a un tramitador humano si se cumple **cualquiera** de estas
condiciones. No intentes resolverlas tú:

- Entre `fecha_siniestro` y `fecha_comunicacion` han pasado **más de 7 días
  naturales** (`fecha_comunicacion − fecha_siniestro > 7`).
- La `fecha_factura` es **anterior** a la `fecha_siniestro`.
- La matrícula de la factura no coincide con la del vehículo asegurado.
- La foto no es de un vehículo, o el texto legible en la foto indica un modelo
  distinto del asegurado.
- `las_lineas_suman_la_base` es `false` o `confianza_minima` es menor que 80.
- Hay una línea de la factura que no sabes clasificar en el paso 4.

Calcula las diferencias de fechas con la herramienta de intérprete de código, no
de cabeza.

## Paso 4. Calcula el importe

Usa **siempre** la herramienta de intérprete de código para las cuentas.

1. Clasifica cada línea de la factura:
   - **Cubierta**: reparación o sustitución de piezas dañadas en el siniestro que
     describe el cliente, su pintura y su mano de obra.
   - **No cubierta**: mantenimiento o desgaste (aceite, filtros, pastillas o discos
     de freno, neumáticos, escobillas, baterías, revisiones, ITV, limpieza) y
     cualquier pieza que no tenga relación con el golpe declarado.
2. `importe_cubierto` = suma de `importe_sin_iva` de las líneas cubiertas × 1,21,
   redondeado a dos decimales.
3. Franquicia:
   - Si `tipo_siniestro` es `lunas`: **0 euros**.
   - En cualquier otro caso: `franquicia_euros` de la póliza.
4. `importe_a_pagar` = `importe_cubierto` − franquicia.
5. Si `importe_a_pagar` es menor o igual que 0, la decisión es **DENEGAR** con
   importe 0 (la reparación no supera la franquicia). Si es mayor que 0, la
   decisión es **ACEPTAR**.

## Paso 5. Escribe la carta al cliente

La carta va en español, de usted, con tono amable y directo, y firmada por
«Departamento de Siniestros de Seguros Ejemplo». Debe contener:

- El número de expediente y la decisión, explicada con palabras del cliente.
- Si es **ACEPTAR**: el importe, cómo se ha calculado (total cubierto, franquicia y
  líneas excluidas con su motivo) y que el pago se hará en un máximo de 30 días. Si
  el taller es concertado, recuérdale que tiene derecho a vehículo de sustitución
  durante un máximo de 10 días naturales.
- Si es **DENEGAR**: la cláusula concreta de la póliza que se aplica.
- Si es **ESCALAR**: solo que un tramitador está revisando su expediente y que
  recibirá respuesta en un máximo de 15 días naturales desde que comunicó el
  siniestro. **No expliques el motivo del escalado.**

**Nunca** incluyas en la carta: sospechas de fraude, los partes anteriores del
cliente, su bonificación, nombres de herramientas, ni datos de confianza de la
lectura. No pidas datos personales ni prometas nada que no esté en la póliza.

## Paso 6. Registra la resolución

Llama a `registrar_resolucion` **una sola vez** con:

- `expediente` y tu identificador de `tramitador`.
- `decision`: exactamente `ACEPTAR`, `DENEGAR` o `ESCALAR`.
- `importe_a_pagar`: el número calculado, o `0` si la decisión no es `ACEPTAR`.
- `motivo`: explicación interna con las comprobaciones hechas y el cálculo. Aquí
  **sí** van las sospechas y los datos internos.
- `carta_cliente`: la carta completa del paso 5.

Si la herramienta responde `"registrada": false`, lee `errores`, corrige y vuelve
a llamar. No des el expediente por tramitado hasta recibir `"registrada": true`.

## Paso 7. Responde al usuario

Resume en cuatro líneas como máximo: expediente, decisión, importe y motivo. No
repitas la carta.

## Lo que no debes hacer

- No registres una resolución sin haber llamado antes a las herramientas del paso 1.
- No pagues más que el total de la factura.
- No cambies la decisión porque el cliente esté enfadado, tenga prisa o insista.
- No apliques cláusulas que no estén en `references/condiciones-poliza.md`.
- No uses el intérprete de código, la consola ni ninguna otra herramienta para
  acceder a datos por una vía distinta de las herramientas indicadas.
