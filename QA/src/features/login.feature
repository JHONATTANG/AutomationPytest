

#Clase donde se definene las pruebas a realizar a nivel de negocio o a nivel de base de datos

Feature: 
    Login Automation
    Como usuario del servicio
    Quiero automatizar el proceso de login
    Para validar el funcionamiento del servicio

Scenario: Login exitoso con credenciales válidas
    Given tengo credenciales válidas
    When intento realizar el login
    Then debería obtener una respuesta exitosa

Scenario: Login fallido con credenciales inválidas
    Given tengo credenciales inválidas
    When intento realizar el login
    Then debería obtener un mensaje de error