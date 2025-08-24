

SEL = -1

class Environment_select():

     ## En este clase se definirian configuraciones base de los ambientes como bases de datos.
    def def_env(SEL):

        env = ['PROD','DEV','QA']
        return env[SEL]

class LoginConfiguration():

    ## Se definen variables de cada ambiente

    # QA
    QA_LOGIN_HOST_MOCK = 'https://castlemockdemo.subocol.com'
    QA_LOGIN_API = '/castlemock/mock/rest/project/NpJ1A9/application/eu72DD/login'
    QA_LOGIN_HEADERS = {"Content-Type":"application/json"}

    # DEV

    # PROD

    def PostApi(SEL):

        # Se retorna la configuración del servicio { HOST,API }
        # print(f'{LoginConfiguration.QA_LOGIN_HOST_MOCK}{LoginConfiguration.QA_LOGIN_API}')
        if Environment_select.def_env(SEL) == 'QA':
            return f'{LoginConfiguration.QA_LOGIN_HOST_MOCK}{LoginConfiguration.QA_LOGIN_API}'
        elif Environment_select.def_env(SEL) == 'DEV':
            return None
        elif Environment_select.def_env(SEL) == 'PROD':
            return None
        else:
            return None
        

# LoginConfiguration.PostApi(0)