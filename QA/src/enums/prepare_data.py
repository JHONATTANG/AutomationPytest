import json
import traceback


class EnmumsData :
    PATH =''
    
    def return_data_json(select):
        # Se ubica el archivo json y se abre   

            if select == 'FAILED':
                PATH = r'c:\Users\JhtG2\Documents\Jhntt\Subocol\PruebaQA\resources\data\fail_login_data.json'
            elif select == 'SUCCESS':
                PATH = r'c:\Users\JhtG2\Documents\Jhntt\Subocol\PruebaQA\resources\data\success_login_data.json'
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
