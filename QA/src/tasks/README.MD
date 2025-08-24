## task

### output | csvexport
Se exporta el resultado de la ejecución de escenarios final en un archivo csv con la estructura: ['id', 'status', 'request', 'response', 'date'].
#### Funciones
- csvExport(data)

### response | validacion_response

Se consulta la data de status y jsonresponse que se generaron al ejecutar el API. 
Retornamos data 

#### Funciones

- validation(status,JsonResponse)<br>
**return:** bool