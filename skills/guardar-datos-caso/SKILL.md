---
name:          guardar-datos-caso
description:   Instrucciones para guardar en el bucket de S3 el resultado de un caso (el informe y la respuesta al cliente). Úsala siempre al terminar de atender un caso, antes de responder al usuario.
---

# Cómo guardar los datos de un caso

Los resultados de un caso se guardan en tu bucket de S3, en la carpeta `salida/ID/`.
UN CASO NO ESTÁ ATENDIDO HASTA QUE SUS FICHEROS ESTÁN EN EL BUCKET!

En los comandos cambia `BUCKET` por el nombre de tu bucket (está en tus instrucciones)
e `ID` por el identificador del caso.

## Ficheros que debes crear:

1. Escribe en `/tmp/caso/informe.json` un JSON con exactamente estas claves:

```json
{
  "caso": "ID",
  "telefono": "",
  "idioma": "es",
  "nombre": null,
  "matricula": null,
  "vehiculo": null,
  "fecha_suceso": null,
  "descripcion_suceso": null,
  "descripcion_danos": null,
  "enfado": "bajo",
  "decision": "ACEPTAR",
  "motivo": "",
  "errores": []
}
```

   - Los datos que no se conozcan valen `null`.
   - En `errores` apunta cualquier comando que haya fallado mientras atendías el caso.

2. El mensaje para el cliente, EN EL IDIOMA DEL CLIENTE, tiene que estar en `/tmp/caso/respuesta.txt`.
   Si el fichero ya existe, NO LO REESCRIBAS: súbelo tal cual está.

## Comando que debes ejecutar:

```bash
aws s3 cp /tmp/caso/informe.json s3://BUCKET/salida/ID/informe.json --region eu-west-1 && aws s3 cp /tmp/caso/respuesta.txt s3://BUCKET/salida/ID/respuesta.txt --region eu-west-1
```

## Salida del comando

Ese comando te informará de 2 subidas, una por fichero. Cada una empieza por `upload:`.

## Caso que se produzca un error al guardar

Si el comando te devuelve un error:
- NO DIGAS QUE EL CASO ESTÁ ATENDIDO
- Vuelve a ejecutar el comando UNA vez
- Si vuelve a fallar, responde al usuario con el error literal.
