from domain.evenimente import Eveniment
from domain.participare import Participant
from domain.persoane import Persoana
from exceptii.erori import Repo_Error

class Repo_obiect:

    def __init__(self, file_path):
        self.__file_path = file_path
        self.__lista = {}

    def __read_all_obiecte_from_file(self):
        with open(self.__file_path,"r") as file:
            self.__lista.clear()
            for line in file.readlines():
                line = line.strip()
                if line != "":
                    parti = line.split(',')
                    id_obiect = parti[0]
                    if len(parti) == 3:
                        nume = parti[1]
                        adresa = parti[2]
                        obiect = Persoana(id_obiect, nume, adresa)
                    if len(parti) == 4:
                        timp = parti[1]
                        data = parti[2]
                        descriere = parti[3]
                        obiect = Eveniment(id_obiect, data, timp, descriere)
                    self.__lista[id_obiect] = obiect

    def __write_all_obiecte_to_file(self):
        with open(self.__file_path, 'w') as file:
            for id_obiect in self.__lista:
                if type(self.__lista[id_obiect]) == Persoana:
                    file.write(id_obiect+ "," + self.__lista[id_obiect].get_nume() + "," + self.__lista[id_obiect].get_adresa() + "\n")
                elif  type(self.__lista[id_obiect]) == Eveniment:
                    file.write(id_obiect+ "," + self.__lista[id_obiect].get_timp() + ", "+ self.__lista[id_obiect].get_data() + "," + self.__lista[id_obiect].get_descriere() + "\n")

    def __append_obiect_to_file(self, obiect):
        with open(self.__file_path, 'a') as file:
            if type(obiect) == Persoana:
                file.write(obiect.get_id() + "," + obiect.get_nume()+ "," +obiect.get_adresa() + "\n")
            elif type(obiect) == Eveniment:
                file.write(obiect.get_id() + "," + obiect.get_timp()+ "," +obiect.get_data() + "," + obiect.get_descriere() + "\n")

    def append_lista(self, obiect):
        """
        obiect care adauga un obiect in lista
        :param: obiect - persoana sau eveniment
        :pre conditii: obiect de tip persoana sau eveniment
        :return:
        """
        self.__read_all_obiecte_from_file()
        if obiect.get_id() in self.__lista:
            raise Repo_Error("Intrare deja existenta!")
        self.__lista[obiect.get_id()] = obiect
        self.__append_obiect_to_file(obiect)

    def sterge(self,obiect_id):
        """
        obiect care sterge un obiect din lista
        :param: obiect_id - idul unei persoane sau al unui eveniment
        :pre conditii:
        :return:
        """
        self.__read_all_obiecte_from_file()
        if obiect_id not in self.__lista:
            raise Repo_Error("Intrare inexistenta!")
        del self.__lista[obiect_id]
        self.__write_all_obiecte_to_file()

    def update_obiect(self,obiect):
        """
        obiect care modifica un obiect din lista
        :param: obiect - persoana/evenimentul modificat
        :pre conditie: obiect - de tip persoana sau eveniment
        :return: 
        """
        self.__read_all_obiecte_from_file()
        if obiect.get_id() not in self.__lista:
            raise Repo_Error("Intrare inexistenta!")
        self.__lista[obiect.get_id()] = obiect
        self.__write_all_obiecte_to_file()

    def cautare(self, obiect_id):
        """
        obiect care cauta un obiect in lista
        :param: obiect_id - id persoana sau eveniment
        :return: persoana/evenimentul cautat(a)
        """
        self.__read_all_obiecte_from_file()
        if obiect_id in self.__lista:
            return self.__lista[obiect_id]
        else: 
            return None
    
    def size_lista(self):
        """
        obiect care returneaza lungimea listei
        """
        return len(self.__lista)

    def get_all_obiecte(self):
        """
        obiect care returneaza elementele din lista
        """
        self.__read_all_obiecte_from_file()
        return self.__lista

    def get_all_keys(self):
        self.__read_all_obiecte_from_file()
        return list(self.__lista.keys())

class Repo_participare:

    def __init__(self, file_path):
        self.__participare = []
        self.__file_path = file_path

    def __read_all_participari_from_file(self):
        with open(self.__file_path,"r") as file:
            self.__participare.clear()
            for line in file.readlines():
                line = line.strip()
                if line != "":
                    parti = line.split(',')
                    id_persoana = parti[0]
                    id_eveniment = parti[1]
                    participant = Participant(id_persoana, id_eveniment)
                    self.__participare.append(participant)

    def __append_obiect_to_file(self, obiect):
        with open(self.__file_path, 'a') as file:
            file.write(obiect.get_persoana() + "," + obiect.get_eveniment() + "\n")

    def append(self, obiect):
        """
        obiect care adauga un obiect in lista
        :param: obiect - o participare
        :pre conditii: obiect de tip participare
        :return:
        """
        self.__read_all_participari_from_file()
        if obiect in self.__participare:
            raise Repo_Error("Intrare existenta!")
        self.__participare.append(obiect)
        self.__append_obiect_to_file(obiect)  

    def get_participari(self, persoana_id):
        """
        
        """
        self.__read_all_participari_from_file
        rez = []
        for i in self.__participare:
            if persoana_id == i.get_persoana():
                rez.append(i)
        return rez

    def get_participanti(self, eveniment_id):
        """
        
        """
        self.__read_all_participari_from_file
        rez = []
        for i in self.__participare:
            if eveniment_id == i.get_eveniment():
                rez.append(i)
        return rez
    
    def get_all_obiecte(self):
        self.__read_all_participari_from_file()
        return self.__participare