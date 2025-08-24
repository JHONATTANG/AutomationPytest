import json

# SE CONOCE LA RUTA DEL DATA LOGIN
PATH='./resources/data/login_data.json'
     

class LogsData :
    
    PATH='./resources/data/login_data.json'
    
    def return_data_json():
        
        # Se extrae la información del archivo json
        with open(PATH) as file:
            try:
                # Se carga el archivo en data
                data = json.load(file) 
            except Exception as err:
                print(f"Unexpected {err=}, {type(err)=}")
                raise
            """#except ValueError as e:
            #print("Oops!  That was no valid number.  Try again...",e)
            #traceback.print_exc()
            #print(f"Error en la petición: {str(e)}")
            """
        return data