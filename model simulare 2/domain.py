class Programare:

    def __init__(self, id, data, nume, cauza, durata):
        self.__id = id
        self.__data = data
        self.__nume = nume
        self.__cauza = cauza
        self.__durata = durata

    def get_id(self):
        """
        functie care returneaza idul unei programari
        """
        return self.__id

    def get_data(self):
        """
        functie care returneaza data unei programari
        """
        return self.__data

    
    def impartire_data(self):
        """
        functie care imparte data
        """
        parti = self.__data.split("-")
        return parti
    
    def get_an(self):
        """
        functie care returneaza anul unei programari
        """
        parti = self.impartire_data()
        return parti[0]

    def get_luna(self):
        """
        functie care returneaza luna unei programari
        """
        parti = self.impartire_data()
        return parti[1]

    def get_zi(self):
        """
        functie care returneaza ziua unei programari
        """
        parti = self.impartire_data()
        return parti[2]

    def get_nume(self):
        """
        functie care returneaza numele unei pisici
        """
        return self.__nume

    def get_cauza(self):
        """
        functie care returneaza cauza unei programari
        """
        return self.__cauza

    def get_durata(self):
        """
        functie care returneaza durata unei programari
        """
        return self.__durata

    