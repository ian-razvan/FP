

from repo import Repo
from service import Service
from teste import Teste
from ui import Ui


repo = Repo("fisier.txt")
service = Service(repo)
ui = Ui(service)
test = Teste()
test.teste()

ui.run()