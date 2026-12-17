from domain import Programare


class Repo:
    def __init__(self, file_name):
        self.__lista = {}
        self.__read_from_frile(file_name)

    def __read_from_frile(self, file_name):
        with open(file_name, "r") as file:
            for line in file.readlines():
                if line != "":
                    parti = line.strip().split(",")
                    id = parti[0]
                    data = parti[1]
                    nume = parti[2]
                    cauza = parti[3]
                    durata = int(parti[4])
                    programare = Programare(id, data, nume, cauza, durata)
                    self.__lista[id] = programare

    def get_all_obiecte(self):
        """
        functie care returneaza lista de programari
        """
        return self.__lista

    def get_lista_nume(self):
        """
        functie care returneaza o lista cu numele tuturor pisicilor cu programare
        """
        rez = []
        for programare in self.__lista.values():
            nume = programare.get_nume()
            if nume not in rez:
                rez.append(nume)
        return rez

    def get_after_data(self, an, luna, zi):
        """
        functie care returneaza o lista programarile dupa o data specificata
        """
        rez = []
        for programare in self.__lista.values():
            ok = False
            if programare.get_an()>an:
                ok = True
            elif programare.get_an() == an and programare.get_luna()>luna:
                ok = True
            elif programare.get_an() == an and programare.get_luna()==luna and programare.get_zi() > zi:
                ok = True
            if ok == True:
                rez.append(programare)
        return rez

    def get_by_nume(self, nume):
        """
        functie care returneaza toate programarile unei pisici
        """
        rez = []
        for programare in self.__lista.values():
            if programare.get_nume() == nume:
                rez.append(programare)
        return rez
