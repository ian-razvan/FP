

class Eveniment:

    def __init__(self, eveniment_id, timp, data, descriere):
        self.__eveniment_id = eveniment_id
        self.__data = data
        self.__timp = timp
        self.__descriere = descriere

    def get_id(self):
        """
        obiect care returneaza id ul unui eveniment
        """
        return self.__eveniment_id

    def get_data(self):
        """
        obiect care returneaza data unui eveniment
        """
        return self.__data

    def get_timp(self):
        """
        obiect care returneaza timpul la care are loc un eveniment
        """
        return self.__timp

    def get_descriere(self):
        """
        obiect care returneaza descrierea unui eveniment
        """
        return self.__descriere

    def set_data(self, data):
        """
        obiect care seteaza data unui eveniment
        """
        self.__data = data

    def set_id(self, eveniment_id):
        """
        obiect care seteaza idul unui eveniment
        """
        self.__id = eveniment_id

    def set_descriere(self, descriere):
        """
        obiect care seteaza descrierea unui eveniment
        """
        self.__descriere = descriere

    def set_timp(self, timp):
        """
        obiect care seteaza timpul unui eveniment
        """
        self.__timp  =timp

    def __equ__(self, eveniment):
        return self.__eveniment_id == eveniment.get_id

    def __str__(self):
        return f"ID: {self.__eveniment_id}, {self.__descriere}, ora:{self.__timp}, data:{self.__data}"