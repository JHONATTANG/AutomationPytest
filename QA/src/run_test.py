

from test_login import test
from src.tasks.output.csvExport import export

data = test.validacion_escenarios()
export.csvExport(data)
test.test_successful_login()
test.test_failed_login()



# @pytestmark investigarlo, se pega con jenkins
