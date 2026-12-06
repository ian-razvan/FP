from infrastructura.validator import Validator_evenimente, Validator_participant, Validator_persoane
from infrastructura.repository import Repo_obiect, Repo_participare
from service.service import Service_evenimente, Service_participare, Service_persaone
from teste import Teste
from ui.consola import Ui

repo_perosane = Repo_obiect('repo_persoane.txt')
repo_eveniemnte = Repo_obiect('repo_evenimente.txt')
repo_participare = Repo_participare('repo_participari.txt')
val_persoana = Validator_persoane()
val_eveniment = Validator_evenimente()
val_participare = Validator_participant()
srv_persoane = Service_persaone(repo_perosane, val_persoana)
srv_evenimente = Service_evenimente(repo_eveniemnte, val_eveniment)
srv_participare = Service_participare(repo_participare, val_participare, repo_perosane, repo_eveniemnte )
ui = Ui(srv_persoane, srv_evenimente, srv_participare)
teste = Teste()
teste.run_all_teste()
ui.meniu()