import pytest
from endpoints.getAPI import RequestAPI
from tasks.response.validation_response import ValidationResponse
from enums.escenarios import esc


import datetime

hora_actual = datetime.datetime.now()


data = []



class test:
    def test_successful_login():
        # Arrange
        response = RequestAPI.createRequest("SUCCESS")
        result = ValidationResponse.validation(response[0],response[2])
        
        # Assert
        #assert result



    def test_failed_login():
        # Arrange
        response = RequestAPI.createRequest("FAILED")
        result = ValidationResponse.validation(response[0],response[2])
        
        # Assert
        #assert result

    def validacion_escenarios():    
        i=0
        for d in esc.list:
            print("Escenario ",d)
            response = RequestAPI.createRequest(d)
            result = ValidationResponse.validation(response[0],response[2]) 
            
            data.append([i,response[0],response[1],response[2],hora_actual])
            i=+1
        return data
            
    



        
