import json
import traceback
import json,requests

LOGIN_HOST_MOCK = 'https://castlemockdemo.subocol.com'
LOGIN_API = '/castlemock/mock/rest/project/NpJ1A9/application/eu72DD/login'
LOGIN_HEADERS = {"Content-Type":"application/json"}

select = 'SUCCESS'

if select == 'FAILED':
    PATH = r'c:\Users\JhtG2\Documents\Jhntt\Subocol\PruebaQA\resources\data\fail_login_data.json'
elif select == 'SUCCESS':
    PATH = r'c:\Users\JhtG2\Documents\Jhntt\Subocol\PruebaQA\resources\data\success_login_data.json'

PATH = r'c:\Users\JhtG2\Documents\Jhntt\Subocol\PruebaQA\resources\data\success_login_data.json'

PATH = r"C:\Users\JhtG2\Documents\Jhntt\Trabajo\Subocol\PruebaAutomation\PruebaTecnica2\success_login_data.json"
with open(PATH) as file:
                try:
                    # Se carga el archivo en data
                    data = json.load(file) 
                except Exception as err:
                    print(f"Unexpected {err=}, {type(err)=}")
                    raise
                """except ValueError as e:
                    print("Oops!  That was no valid number.  Try again...",e)
                    traceback.print_exc()
                    print(f"Error en la petición: {str(e)}")
                   """
                # Print data
            # return data

print(data)



class LoginConfiguration:
    LOGIN_HOST_MOCK = 'https://castlemockdemo.subocol.com'
    LOGIN_API = '/castlemock/mock/rest/project/NpJ1A9/application/eu72DD/login'
    LOGIN_HEADERS = {"Content-Type":"application/json"}

    def post_api():
        return f'{LoginConfiguration.LOGIN_HOST_MOCK}{LoginConfiguration.LOGIN_API}'




class EnmumsData :
    PATH =''
    
    def return_data_json(select):
        # Se ubica el archivo json y se abre   

            if select == 'FAILED':
                PATH = r'c:\Users\JhtG2\Documents\Jhntt\Subocol\PruebaQA\resources\data\fail_login_data.json'
            elif select == 'SUCCESS':
                PATH = r'c:\Users\JhtG2\Documents\Jhntt\Trabajo\Subocol\PruebaQA\resources\data\success_login_data.json'
            else : 
                #PATH = r''
                return {'status':'NoSuchFile'}
            with open(PATH) as file:
                try:
                    # Se carga el archivo en data
                    data = json.load(file) 
                except Exception as err:
                    print(f"Unexpected {err=}, {type(err)=}")
                    raise
                """except ValueError as e:
                    print("Oops!  That was no valid number.  Try again...",e)
                    traceback.print_exc()
                    print(f"Error en la petición: {str(e)}")
                   """
                # Print data
            return data


LOGIN_HEADERS = {"Content-Type":"application/json"}


class RequestAPI:
    # header request
    
    
    def createRequest(select):
        API = LoginConfiguration.post_api()

        # Consulta de enums preparedata | json body
        jsonRequest = EnmumsData.return_data_json(select)
    
        try:
            # peticion POST
            response = EnmumsData.requests.post(
                API,
                json = jsonRequest,
                headers = RequestAPI.LOGIN_HEADERS
            )
            print(response)
        except requests.RequestException as e:
            raise Exception(f"Error en la petición: {str(e)}")
        
        # Escritura output.json
        with open('./src/output/output.json', 'w') as f:
            json.dump(response.json(), f)


        return response.status_code,jsonRequest,response.json()


RequestAPI.createRequest("SUCCESS")