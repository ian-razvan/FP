from domain.domeniu import Material


class Repo_materiale:

    def __init__(self, file):
        self.__file = file
        self.__lista = {}

    def __read_from_file(self):
        """
        functie pt citirea din fisier
        """
        with open(self.__file, "r") as f:
            for line in f.readlines():
                line.strip()
                if line != "":
                    parti = line.split(",")
                    cod = parti[0]
                    denumire = parti[1]
                    um = int(parti[2])
                    stoc = int(parti[3])
                    pret = float(parti[4])
                    material = Material(cod, denumire, um, stoc, pret)
                    self.__lista[cod] = material

    def __write_to_file(self, nume, lista):
        """
        functie pt scrierea in fisier dintr-o lista
        """
        with open(nume, "w") as f:
            if nume == "valoare.txt":
                for cod in lista:
                    f.write(cod + "," + self.__lista[cod].get_denumire() + "," + str(self.__lista[cod].get_stoc()) + "," + str(self.__lista[cod].get_pret()) + "\n")
            elif nume == "fisier.txt":
                for cod in lista:
                    f.write(cod + "," + self.__lista[cod].get_denumire() + "," + str(self.__lista[cod].get_um()) + "," + str(self.__lista[cod].get_stoc()) + "," + str(self.__lista[cod].get_pret()) + "\n")
                
    def scriere(self, nume, lista):
        self.__write_to_file(nume, lista)

    def cautare(self, cod):
        """
        functie care returneaza un material dupa cod daca acesta exista
        """
        self.__read_from_file()
        if cod in self.__lista:
            return self.__lista[cod]
        else:
            return None

    def get_all_obiecte(self):
        """
        returneaza lista de obiecte
        """
        self.__read_from_file()
        return self.__lista


