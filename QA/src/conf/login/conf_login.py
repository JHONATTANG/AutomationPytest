import os

class LoginConfiguration:

    LOGIN_HOST_MOCK = 'https://castlemockdemo.subocol.com'
    LOGIN_API = '/castlemock/mock/rest/project/NpJ1A9/application/eu72DD/login'
    LOGIN_HEADERS = {"Content-Type":"application/json"}

    def post_api():
        return f'{LoginConfiguration.LOGIN_HOST_MOCK}{LoginConfiguration.LOGIN_API}'
        if __name__ == '__name__':
            return f'{LoginConfiguration.LOGIN_HOST_MOCK}{LoginConfiguration.LOGIN_API}'
        """if os.getenv('ENVIRONMENT') == 'mock':
            print(f'{LoginConfigutarion.LOGIN_HOST_MOCK}{LoginConfigutarion.LOGIN_API}')
            return f'{LoginConfigutarion.LOGIN_HOST_MOCK}{LoginConfigutarion.LOGIN_API}'
        else:
            return None"""