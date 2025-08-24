import json,requests

from src.conf.login.conf_login import LoginConfiguration
from src.enums.prepare_data import EnmumsData


class RequestAPI:
    # header request
    LOGIN_HEADERS = {"Content-Type":"application/json"}
    
    def createRequest(select):
        API = LoginConfiguration.post_api()

        # Consulta de enums preparedata | json body
        jsonRequest = EnmumsData.return_data_json(select)
    
        try:
            # peticion POST
            response = requests.post(
                API,
                json = jsonRequest,
                headers = RequestAPI.LOGIN_HEADERS
            )
        except requests.RequestException as e:
            raise Exception(f"Error en la petición: {str(e)}")
        
        # Escritura output.json
        with open('./src/output/output.json', 'w') as f:
            json.dump(response.json(), f)


        return response.status_code,jsonRequest,response.json()

