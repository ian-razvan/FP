class Material:

    def __init__(self, cod, denumire, um, stoc, pret):
        self.__cod = cod
        self.__denumire = denumire
        self.__um = um
        self.__stoc =stoc
        self.__pret = pret

    def get_cod(self):
        """
        returneaza codul unui material
        """
        return self.__cod
    
    def get_denumire(self):
        """
        returneaza denumirea unui material
        """
        return self.__denumire
    
    def get_um(self):
        """
        returneaza marimea in (unitati de masura um) a unui material
        """
        return self.__um
    
    def get_stoc(self):
        """
        returneaza cantitatea din stoc unui material
        """
        return self.__stoc
    
    def get_pret(self):
        """
        returneaza pretul unui material
        """
        return self.__pret

    def set_stoc(self, stoc):
        """
        functie care seteaza stocul unui material
        """
        self.__stoc = stoc

class Vanzare_dto:

    def __init__(self, id_vanzare, cod, denumire, cantitate, valoare):
        self.__id = id_vanzare
        self.__cod = cod
        self.__denumire = denumire
        self.__cantitate = cantitate
        self.__valoare = valoare

    def get_denumire(self):
        return self.__denumire

    def get_cantitate(self):
        return self.__cantitate

    def get_valoare(self):
        return self.__valoare