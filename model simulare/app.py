
from repo.repo import Repo_materiale
from service.service import Service
from ui.ui import Ui

#Lucas Mare

repo = Repo_materiale("fisier.txt")
service = Service(repo)
ui = Ui(service)
ui.run()