from domain.evenimente import Eveniment
from domain.participare import Participant
from domain.persoane import Persoana
from exceptii.erori import Repo_Error
from infrastructura.repository import Repo_obiect, Repo_participare
from infrastructura.validator import Validator_evenimente, Validator_participant, Validator_persoane
import unittest

from service.service import Service_persaone

class Teste(unittest.TestCase):

    def test_get_id_persoana(self):
        persoana = Persoana("0","0","0")
        self.assertTrue(persoana.get_id()=="0", "Nu merge")

    def test_get_nume(self):
        persoana = Persoana("0","0","0")
        self.assertTrue(persoana.get_nume()=="0", "Nu merge")

    def test_get_adresa(self):
        persoana = Persoana("0","0","0")
        self.assertTrue(persoana.get_adresa()=="0", "Nu merge")

    def test_get_id_eveniment(self):
        eveniemnt = Eveniment("0",0,0,0)
        self.assertTrue(eveniemnt.get_id()=="0", "Nu merge")

    def test_get_timp(self):
        eveniemnt = Eveniment("0","0","0","0")
        self.assertTrue(eveniemnt.get_timp()=="0", "Nu merge")

    def test_get_data(self):
        eveniemnt = Eveniment("0","0","0","0")
        self.assertTrue(eveniemnt.get_timp()=="0", "Nu merge")

    def test_get_descriere(self):
        eveniemnt = Eveniment("0","0","0","0")
        self.assertTrue(eveniemnt.get_timp()=="0", "Nu merge")

    def test_get_all_obiecte(self):
        open('test.txt', "w").close()
        repo = Repo_obiect('test.txt')
        self.assertTrue(repo.get_all_obiecte() == {}, "Nu merge")

    def test_append_lista_repo_obiect(self):
        open('test.txt', "w").close()
        repo = Repo_obiect('test.txt')
        persoana = Persoana("0","0","0")

        try:
            repo.append_lista(persoana)
        except Repo_Error:
            assert False
        
        try:
            repo.append_lista(persoana)
        except Repo_Error:
            assert True
        open('test.txt', "w").close()

    def test_sterge_repo_obiect(self):
        open('test.txt', "w").close()
        repo = Repo_obiect('test.txt')
        persoana = Persoana("0","0","0")
        repo.append_lista(persoana)
        try: 
            repo.sterge("0")
        except Repo_Error:
            assert False
        
        try:
            repo.sterge("0")
        except Repo_Error:
            assert True
        self.assertTrue(repo.get_all_obiecte() == {}, "Nu merge")
        open('test.txt', "w").close()

    def test_cautare_repo_obiect(self):
        open('test.txt', "w").close()
        repo = Repo_obiect('test.txt')
        persoana = Persoana("0","0","0")
        repo.append_lista(persoana)
        self.assertTrue(repo.cautare("123") == None, "Nu merge")
        open('test.txt', "w").close()

    def test_append_repo_participare(self):
        open('test.txt', "w").close()
        repo = Repo_participare('test.txt')
        inscriere = Participant("0", "0")
        try:
            repo.append(inscriere)
        except Repo_Error:
            assert False
        
        try:
            repo.append(inscriere)
        except Repo_Error:
            assert True
        open('test.txt', "w").close()

    def test_get_participari(self):
        open('test.txt', "w").close()
        repo = Repo_participare('test.txt')
        inscriere = Participant("0", "0")
        lista = []
        lista.append(inscriere)
        repo.append(inscriere)
        self.assertTrue(repo.get_participari("0") == lista, "Nu merge")
        open('test.txt', "w").close()

    def test_get_participanti(self):
        open('test.txt', "w").close()
        repo = Repo_participare('test.txt')
        inscriere = Participant("0", "0")
        lista = []
        lista.append(inscriere)
        repo.append(inscriere)
        self.assertTrue(repo.get_participanti("0") == lista, "Nu merge")
        open('test.txt', "w").close()

    def test_service_adauga_persoane(self):
        open('test.txt', "w").close()
        persoana = Persoana("0", "0", "0")
        repo= Repo_obiect("test.txt")
        validator = Validator_persoane
        service = Service_persaone(repo, validator)
        service.adauga("0", "0", "0")
        dict = {"0": persoana}
        self.assertEqual(service.get_all_obiecte(), dict, None)
        open('test.txt', "w").close()

    @staticmethod
    def test_validare_evenimente():
        eveniment = Eveniment("", "0", "0", "0")
        validator = Validator_evenimente()
        try:
            validator.validare(eveniment)
        except Exception:
            assert True    

    @staticmethod
    def test_validare_persoane():
        persoana = Persoana("", "0", "0")
        validator = Validator_persoane()
        try:
            validator.validare(persoana)
        except Exception:
            assert True

    @staticmethod
    def test_validator_participant():
        persoana = ("1", "0", "0")
        eveniment = Eveniment("0", "0", "0", "0")
        participant = Participant("1", "0")
        repo_persoane = Repo_obiect("test.txt")
        repo_eveniment = Repo_obiect("test.txt")
        repo_eveniment.append_lista(eveniment)
        validator = Validator_participant()
        try:
            validator.validare("1", "0", repo_persoane, repo_eveniment)
        except Exception:
            assert True

    def run_all_teste(self):
        self.test_get_id_persoana()
        self.test_get_id_eveniment()
        self.test_get_adresa()
        self.test_get_data()
        self.test_get_descriere()
        self.test_get_nume()
        self.test_get_timp()
        self.test_validare_evenimente()
        self.test_validare_persoane()
        self.test_append_lista_repo_obiect()
        self.test_append_repo_participare()
        self.test_get_all_obiecte()
        self.test_cautare_repo_obiect()
        self.test_get_participanti()
        self.test_get_participari()
        self.test_sterge_repo_obiect()
        self.test_validator_participant()