# Estructura de Prueba Técnica 1


## Desarrollo de un Script de Automatización en Python


*Jhonattan González<br>
Tecnólogo en Electrónica | Ingeniero en Telecomunicaciones<br>
Bogotá D.C., Colombia<br>
jhonattan.gonzalez.38@gmail.com*<br>

___

### Resumen

Para estas pruebas se hace uso del patrón Screenplay.<br>
Todo el proyecto fue denominado PruebaQA

**TENER EN CUENTA**
***Ejecutar run_test para validar la prueba en base a los escenarios planteados en enums***

> **Estructura arbol**
>> **conf**<br>
Permite realizar las configuraciones de proyecto (url, constantes, etc)
>
>> **endpoints**<br>
Se gestionan las peticiones a los diferentes servicio
>
>> **enums**<br>
++
>
>> **exceptions**<br>
Clases que controlan las excepciones retornadas por los servicios utilizados
>
>> **factories**<br>
Clases que permiten obtener el dato especifico del banco de datos alojado en resources/data/{ambiente} datos previamente definidos en el cual el cambio de un valor habilita un escenario de prueba
>
>> **facts**<br>
Permite definir las precondiciones necesarias para ejecutar la prueba
>
>> **features**<br>
Clase donde se definene las pruebas a realizar a nivel de negocio o a nivel de base de datos
>
>> **tasks**<br>
Clases que permiten realizar las tareas necesarias para definir los pasos de la prueba
>
>> **util**<br>
Funciones transversales al proyecto

___

### Desarrollo de prueba

1. Automatizar login
    - Desarrollar Script en python que permita simular el login exitoso y fallido al servicio.
    - https://castlemockdemo.subocol.com/castlemock/mock/rest/project/NpJ1A9/application/eu72DD/login 
    - El servicio requiere los datos de ingreso (session, email, password, tokenReCaptcha) que serán leídos desde un archivo login_data.json
2. Requerimientos
    - Implementar patrón ScreenPlay
    - Leer y sar datos del archivo login_data.json
    - Validar la respuesta exitosa y fallida
    - Añadir comentarios explicativos sobre ajustes e investigaciones que se hayan realizado
3. Archivos
    - PruebaQA/resources/data/{file}.json
4. Entregables
    - Archivo Python
    - Archivo README.md
    **- PruebaQA.rar**
    **- README.md**
    **- run_test.py**
___
___

# Checklist
## Login


Se realiza la consulta del ambiente y se retorna el endpoint

en este caso solo retornamos el endpoint.
#### Funciones

- post_api()<br>
**return:** Endpoint de catlemock
## endpoints


Se genera el request tipo post para el endpoint de login con la estructura necesaria

Retornamos status code y Response y generamos el archivo repsonse json en carpeta output
#### Funciones

- createRequest()<br>
**return:** statusCode, Response
## enums

### escenarios
Se plantean los escenarios que se deben ejecutar, en este caso solo se genera la lista de estados.
#### Funciones
- null

### Prepare_data

Se consulta el json según el escenario, y luego se asigna a *data*. En la función solicitamos el *select* o escenario asignado
Retornamos data 

#### Funciones

- return_data_json(select)<br>
**return:** data
## exceptions

no data
## factories

no data
## facts

no data
## features

definición de features, pruebas a realizar
## output

exportación de resultados

se obtiene archivo json y archivo csv con los escenarios ejecutados.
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
___

### CONCLUSIONES


- Se deben hacer diferentes consultas para poder manejar el tema de relatives imports por que se generaba un error común en python *ttempted relative import with no known parent package* haciendo consultas a foros de reddit, startoverflow y youtube 
    -  https://discuss.python.org/t/relative-imports/43183 
    - https://www.youtube.com/watch?v=pm1IK0fBuhw
    - https://es.stackoverflow.com/questions/401804/python-importerror-attempted-relative-import-with-no-known-parent-package
    - https://stackoverflow.com/questions/16981921/relative-imports-in-python-3
    - https://www.geeksforgeeks.org/how-to-fix-importerror-attempted-relative-import-with-no-known-parent-package/

- En el caso de pytest o selenium, no se hacen uso de estos, por ser dos escenarios sencillos, el cual rapidamente se obtiene respuesta y se ejecuta un archivo de reporte para ver resultados.
