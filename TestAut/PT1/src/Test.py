
import pytest

from src.endpoints.MOCK import RequestAPI as Rq_API
from src.factories.extract_info_login import LogsData as data
from src.utils.data.convert_tojson import extract_log,save_json
from src.tasks.pruebas import procesamiento_prueba as proc


# Rq_API.createRequest(AMBIENTE = 1)

# list = ['OTHER','FAILED','SUCCESS']



# Rq_API.createRequest(AMBIENTE = 1)

def test_Data_ok_status():
    status = proc.testData()
    print(status)
    for response in status:
        assert response == 200 
    


"""
data_test = ()
for row in extract_log.extract_data()[0]:
    data_list.append(row)

@pytest.mark.parametrize(
    extract_log.extract_data()[0]
)
def testData(email,nombre,password):
    save_json.add_data(email,password)
    status = Rq_API.createRequest(AMBIENTE = 1)[0]
    assert status == 200
"""
"""
def testData():
    assert


([
            ['email', 'nombre', 'password'], 
            ['mgabriel0@squarespace.com', 'Melosa', 'cS6+14!k%***z'], 
            ['lcull1@jimdo.com', 'Lina', 'gS7#!$slG**!k1'], 
            ['averheijden2@taobao.com', 'Alexandre', 'dH4#Fv$M47'], 
            ['semm3@usda.gov', 'Stacy', 'dR0*ODCGY#e'], 
            ['loginexitoso@subocol.com', 'Jhonattan', '133deF4*'], 
            ['kstichel4@pinterest.com', 'Karlotta', 'fK0*?#!ABVYI'], 
            ['loginemailnotienecognitoidenbasededatos@subocol.com', 'Fakes', 'A1b2C3d4E5f6G7h8I9j0K1l2M3n4O5p6Q7r8S9t0U1v2W3x4Y5z6a7B8c9D'],
            ['lsoreau5@chicagotribune.com', 'Loren', 'eF1+Pws!+*'], 
            ['aferrari6@who.int', 'Ange', '#zH3##*w3a0!6v#'],
            ['tcullrford7@opensource.org', 'Tyrone', 'cW8%nGq%..'],
            ['gagott8@gnu.org', 'Gunar', '*gJ4=#**', 'GZY#8*'],
            ['eadams9@globo.com', 'Elyssa', 'jR9#o#!!=3']
], 13)
"""

"""
def validacion_escenarios():    
        i=0
        for d in list:
            print("Escenario ",d)
            response = RequestAPI.createRequest(d)
            result = ValidationResponse.validation(response[0],response[2]) 
            
            data.append([i,response[0],response[1],response[2],hora_actual])
            i=+1
        return data
"""
            