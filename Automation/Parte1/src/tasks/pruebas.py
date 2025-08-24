import json

from src.endpoints.MOCK import RequestAPI as Rq_API
from src.factories.extract_info_login import LogsData as data
from src.utils.data.convert_tojson import extract_log,save_json

import datetime



class procesamiento_prueba:

    def procesamiento():
        hora_actual = datetime.datetime.now()
        data_test = []
        for row in extract_log.extract_data()[0]:
            form = save_json.add_data(row[0],row[2])
            
            with open('./resources/data/login_data.json', 'w+') as f:
                json.dump(form, f)
            
            d = [
                form,
                Rq_API.createRequest(AMBIENTE = 2)[0],
                Rq_API.createRequest(AMBIENTE = 2)[2],
                str(hora_actual)
            ]
            data_test.append(d)
            with open('./src/output/output.json', 'w+') as f:
                json.dump(data_test, f)
        


    def testData():
        PATH='./src/output/output.json'
        procesamiento_prueba.procesamiento()
    
        
        # Se extrae la información del archivo json
        with open(PATH) as file:
            try:
                # Se carga el archivo en data
                data = json.load(file) 
            except Exception as err:
                print(f"Unexpected {err=}, {type(err)=}")
                raise

        status = []
        print(data)
        for i in range(len(data)):
            #print(data[i])  
            status.append(data[i][1])
        print(status)
        return status

procesamiento_prueba.testData()
# print(procesamiento_prueba.testData())




