from domain.domeniu import Vanzare_dto


class Service:

    def __init__(self, repo):
        self.__repo = repo

    def get_materiale_by_valoare(self, valoare):
        """
        functie care returneaza un dictionar cu materialele care au o valoare mai mare decat cea introdusa
        """
        rez = {}
        lista = self.__repo.get_all_obiecte()
        for cod in lista:
            pret = lista[cod].get_pret()
            stoc = lista[cod].get_stoc()
            val1 = pret * stoc
            if val1 > valoare:
                rez[cod] =lista[cod]
        return rez

    def functionalitate1(self, valoare):
        """
        functie care ia toate materialele care au valoarea mai mare decat cea data si le scrie in fisier
        """
        rez = self.get_materiale_by_valoare(valoare)
        self.__repo.scriere("valoare.txt", rez)

    def vanzare(self, id, cantitate):
        """
        functie care verifica daca o vanzare este posibila si returneaza materialul cuparat daca este posibila si none daca nu
        """
        material = self.__repo.cautare(id)
        if material != None:
            if material.get_stoc() >= cantitate:
                return material
        return None

    def scriere_tranzac(self, tranzac):
        with open("vanzari.txt", "a") as f:
            f.write(tranzac.get_denumire()+","+str(tranzac.get_cantitate())+","+str(tranzac.get_valoare())+"\n")

    def functionalitate2(self, id_vanzare, id, cantitate):
        """
        functie care se ocupa cu functionalitatea 2
        """
        lista = self.__repo.get_all_obiecte()
        material = self.vanzare(id,cantitate)
        if material != None:
            cod = material.get_cod()
            stoc = material.get_stoc()
            valoare = cantitate * material.get_pret()
            stoc -= cantitate
            material.set_stoc(stoc)
            lista[cod]=material
            self.__repo.scriere("fisier.txt", lista)
            tranzac = Vanzare_dto(id_vanzare, id, material.get_denumire(), cantitate, valoare)
            self.scriere_tranzac(tranzac)
            return True
        else:
            return False
            