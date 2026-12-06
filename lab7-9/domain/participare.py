class Participant:

    def __init__(self, person_id, eveniment_id):
        self.__person = person_id
        self.__eveniment = eveniment_id

    def get_persoana(self):
        """
        
        """
        return self.__person

    def get_eveniment(self):
        """
            
        """
        return self.__eveniment

    def __equ__(self, participare):
        return (self.__person == participare.get_persoana and self.__eveniment == participare.get_eveniemnt)

    def __str__(self):
        return f"Persoana cu idul {self.__person} participa la evenimentul cu idul {self.__eveniment}"
