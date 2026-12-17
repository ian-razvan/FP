
from domain.evenimente import Eveniment
from domain.persoane import Persoana
from domain.participare import Participant
from itertools import islice

class Service_persaone:

    def __init__(self, repo_obiect, validator_obiect):
        self.__repo_obiect = repo_obiect
        self.__validator = validator_obiect

    def adauga(self, persoana_id, nume, adresa):
        """
        obiect de adaugare in repo
        :param: persoana_id - idul unei personae, nume - numele unei persoane, adresa - adresa unei persoane
        :preconditii: persoana_id, nume, adresa - str
        :return: 
        """
        persoana = Persoana(persoana_id, nume, adresa)
        try:
            self.__validator.validare(persoana)
        except Exception as e:
            print(e)
        try:
            self.__repo_obiect.append_lista(persoana)
        except Exception as e:
            print(e)

    def update(self, persoana_id, nume, adresa):
        """
        obiect de modificare in repo
        :param: persoana_id - idul unei personae, nume - numele unei persoane, adresa - adresa unei persoane
        :preconditii: persoana_id, nume, adresa - str
        :return: 
        """
        persoana = Persoana(persoana_id, nume, adresa)
        try:
            self.__validator.validare(persoana)
        except Exception as e:
            print(e)
        try:
            self.__repo_obiect.update(persoana)
        except Exception as e:
            print(e)

    def sterge(self, persoana_id):
        """
        obiect care sterge o intrare din repo
        :param: persoana_id - idul unei personae
        :preconditii: persoana_id
        :return: 
        """
        try:
            self.__repo_obiect.sterge(persoana_id)
        except Exception as e:
            print(e)

    def cautare(self, persoana_id):
        """
        obiect care cauta o intrare din repo
        :param: persoana_id - idul unei personae
        :preconditii: persoana_id
        :return: persoana cautata
        """
        return self.__repo_obiect.cautare(persoana_id)

    def numar_obiecte(self):
        """
        obiect care returneaza nr elementelor din repo

        """
        return self.__repo_obiect.size_lista()

    def get_all_obiecte(self):
            """
            obiect care returneaza elementele din lista
            """
            return self.__repo_obiect.get_all_obiecte()

class Service_evenimente:
    def __init__(self, repo_obiect, validator_obiect):
        self.__repo_obiect = repo_obiect
        self.__validator = validator_obiect
    
    def adauga(self, eveniment_id, timp, data, descriere):
        """
        obiect de adaugare in repo
        :param: eveniment_id - idul unui eveniment, timp - ora la care inecepe evenimentul, data - data evenimentului, descriere - descrierea evenimentului
        :preconditii: eveniment_id, descriere - str timp, data - datetime
        :return: 
        """
        eveniment = Eveniment(eveniment_id, timp, data, descriere)
        try:
            self.__validator.validare(eveniment)
        except Exception as e:
            print(e)
        try:
            self.__repo_obiect.append_lista(eveniment)
        except Exception as e:
            print(e)

    def update(self, eveniment_id, timp, data, descriere):
        """
        obiect de modificare in repo
        :param: eveniment_id - idul unui eveniment, timp - ora la care inecepe evenimentul, data - data evenimentului, descriere - descrierea evenimentului
        :preconditii: eveniment_id, descriere - str timp, data - datetime
        :return: 
        """
        eveniment = Eveniment(eveniment_id, timp, data, descriere)
        try:
            self.__validator.validare(eveniment)
        except Exception as e:
            print(e)
        try:
            self.__repo_obiect.update(eveniment)
        except Exception as e:
            print(e)
    
    def sterge(self, eveniment_id):
        """
        obiect care sterge o intrare din repo
        :param: eveniment_id - idul unui eveniment
        :preconditii: eveniment_id
        :return: 
        """
        try:
            self.__repo_obiect.sterge(eveniment_id)
        except Exception as e:
            print(e)
    
    def cautare(self, eveniemnt_id):
        """
        obiect care cauta o intrare din repo
        :param: eveniment_id - idul unui eveniment
        :preconditii: eveniment_id
        :return: evenimentul cautat
        """
        return self.__repo_obiect.cautare(eveniemnt_id)
    
    def numar_obiecte(self):
        """
        obiect care returneaza nr elementelor din repo        
        """
        return self.__repo_obiect.size_lista()

    def get_all_obiecte(self):
        """
        obiect care returneaza elementele din lista
        """
        return self.__repo_obiect.get_all_obiecte()

class Service_participare:

    def __init__(self,repo_participare, validator_participant, repo_persoane, repo_evenimente):
        self.__repo_participare = repo_participare
        self.__validator = validator_participant
        self.__repo_persoane = repo_persoane
        self.__repo_evenimente = repo_evenimente

    def adauga(self, persoana_id, eveniment_id):
        """
        obiect care adauga o participare in repo
        :param: eveniment- un eveniment, persoana - o persoana
        :preconditii: 
        :return: 
        """
        try: 
            self.__validator.validare(persoana_id, eveniment_id, self.__repo_persoane, self.__repo_evenimente)
        except Exception as e:
            print(e)
        participare = Participant(persoana_id, eveniment_id)
        try:
            self.__repo_participare.append(participare)
        except Exception as e:
            print(e)

    def get_all_obiecte(self):
        return self.__repo_participare.get_all_obiecte()

    def get_shown(self):
        """
        functie care returneaza inscrierile existente(care nu au fost ascunse)
        """
        lista = self.__repo_participare.get_all_obiecte()
        rez = []
        for i in lista:
            persoana_id = i.get_persoana()
            eveniment_id = i.get_eveniment()
            if persoana_id in self.__repo_persoane.get_all_keys() and eveniment_id in self.__repo_evenimente.get_all_keys():
                rez.append(i)
        return rez

    def lista_evenimente(self, lista:list):
        """
        functie recursiva care returneaza lista de evenimente la care participa o persoana dupa id
        :param: person_id - idul unei persoane
        :pre conitii: id valid
        :post conditii:
        :return: lista de evenimente
        """
        if len(lista) == 0:
            return []
        eveniment_curent = self.__repo_evenimente.cautare(lista[0].get_eveniment())
        return [eveniment_curent] + self.lista_eveniment(lista[1:])

    def sort_descriere(self, person_id):
        """
        functie care sorteaza lista de evenimente dupa descriere si data
        """
        """
        analiza complexitate:
        Caz favorabil
        Lista este deja sortata: O(n)

        Caz nefavorabil = Caz mediu:
        O(n * log n)
        """
        lista = self.__repo_participare.get_participari(person_id)
        return sorted(self.lista_evenimente(lista), key = lambda item: (item.get_descriere(), item.get_data()))

    def create_dict_persoane(self):
        """
        functie care creeaza un dictionar in care cheia este idul unei persoane iar valoarea numar evenimentelor la care participa
        """
        lista = self.__repo_persoane.get_all_keys()
        numar = {}
        for i in lista:
            even = self.__repo_participare.get_participari(i)
            numar[i] = len(self.lista_evenimente(even))
        return numar

    def get_max(self):
        """
        functie care returneaza un dictionar cu persoanele care participa la numar maxim de eveniemnte
        """
        scor = self.create_dict_persoane()
        max_scor = max(scor.values())
        egal = {k: v for k, v in scor.items() if v == max_scor}
        return egal

    def lista_persoane(self, lista:list):
        """
        functie recursiva care returneaza lista de persoane care participa la un eveniment dupa id
        :param: eveniment_id - idul unui eveniment
        :pre conitii: id valid
        :post conditii:
        :return: lista de persoane
        """
        if len(lista) == 0:
            return []
        persoana_curenta = self.__repo_persoane.cautare(lista[0].get_persoana())
        return [persoana_curenta] + self.lista_persoane(lista[1:])
        
    def create_dict_evenimente(self):
        """
        functie care creeaza un dictionar in care cheia este idul unui eveniment iar valoarea numarul persoanelor care participa la acel eveniment
        """        
        lista = self.__repo_evenimente.get_all_keys()
        numar = {}
        rez = []
        for i in lista:
            pers = self.__repo_participare.get_participanti(i)
            numar[i] = len(self.lista_persoane(pers))
        return numar

    def sort_nume(self, eveniment_id):
        """
        functie care sorteaza lista de persoane dupa nume
        """
        lista = self.__repo_participare.get_participanti(eveniment_id)
        return self.selection_sort(self.lista_persoane(lista), key = lambda item: (item.get_nume(), item.get_id()))

    def sorted_evenimente(self):
        """
        functie care sorteaza evenimentele dupa participanti si returneaza top 20%
        """
        lista = self.create_dict_evenimente()
        lista = {k: v for k, v in sorted(lista.items(), key = lambda item: item[1])}
        return dict(islice(lista.items(), len(lista)//5))

    def selection_sort(self, lista:list, key = lambda x:x):
        """
        functie care sorteaza elementele unei liste
        :param: lista -  o lista de elemente
        :pre conitii:
        :post conditii:
        :return: lista ordonata crescator (lista[0] < lista[1] ...)
        """
        for i in range(0,len(lista)-1):
            for j in range(i+1,len(lista)):
                if key(lista[j])<key(lista[i]):
                    lista[i],lista[j] = lista[j],lista[i]
        return lista

def cocktailSort(self, a:list, key =lambda x:x):
    """
    functie care sorteaza o lista
    :param: a - o lista
    :pre conditii:
    :post conditii:
    :return: lista sortata crescator
    """
    n = len(a)
    swapped = True
    start = 0
    end = n-1
    while (swapped==True):

        swapped = False
        for i in range (start, end):
            if (key(a[i]) > key(a[i+1])) :
                a[i], a[i+1]= a[i+1], a[i]
                swapped=True

        if (swapped==False):
            break
        swapped = False

        end = end-1

        for i in range(end-1, start-1,-1):
            if (key(a[i]) > key(a[i+1])):
                a[i], a[i+1] = a[i+1], a[i]
                swapped = True
        start = start+1
