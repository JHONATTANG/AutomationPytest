import json, requests

from src.conf.conf_login import LoginConfiguration as login
from src.factories.extract_info_login import LogsData as data


class RequestAPI:

    # header request
    LOGIN_HEADERS = {"Content-Type":"application/json"}

    def createRequest(AMBIENTE):
        API = login.PostApi(AMBIENTE)

        # Consulta | json body
        jsonRequest = data.return_data_json()
    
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
        #with open('./src/output/output.json', 'w') as f:
        #    json.dump(response.json(), f)


        return response.status_code,jsonRequest,response.json()

