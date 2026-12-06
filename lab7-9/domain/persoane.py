class Persoana:

    def __init__(self, person_id, nume, adresa):
        self.__person_id = person_id
        self.__nume = nume
        self.__adresa = adresa

    def get_id(self):
        """
        obiect care returneaza id ul unei persaone
        """
        return self.__person_id

    def get_nume(self):
        """
        obiect care returneaza numele unei persaone
        """
        return self.__nume

    def get_adresa(self):
        """
        obiect care returneaza adresa unei persaone
        """
        return self.__adresa

    def set_adresa(self, adresa):
        """
        obiect care seteaza adresa unuei persoane
        """
        self.__adresa = adresa

    def set_id(self, person_id):
        """
        obiect care seteaza idul unuei persoane
        """
        self.__person_id = person_id

    def set_nume(self, nume):
        """
        obiect care seteaza numele unuei persoane
        """
        self.__nume = nume

    def __equ__(self, persoana):
        return self.__person_id == persoana.get_id

    def __str__(self):
        return f"ID: {self.__person_id}, nume: {self.__nume}, adresa: {self.__adresa}"