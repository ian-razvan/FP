
class Validator_persoane:

    @staticmethod
    def validare(persoana):
        """
        obiect pentru validarea unei persoane
        """
        erori = ""
        if persoana.get_id() == "":
            erori += "id invalid!\n"
        if persoana.get_nume()=="":
            erori += "nume invalid!\n"
        if persoana.get_adresa()=="":
            erori += "adresa invalida!\n"
        if len(erori)>0:
            raise ValueError(erori)

class Validator_evenimente: 
    
    @staticmethod
    def validare(eveniment):
        """
        obiect pentru validarea unui eveniment
        """
        erori = ""
        if eveniment.get_id() == "":
            erori += "id invalid!\n"
        if eveniment.get_descriere()=="":
            erori += "descriere invalida!\n"
        if eveniment.get_data()=="":
            erori += "data invalida!\n"
        if eveniment.get_timp() == "":
            erori+="timp invalid!\n"
        if len(erori)>0:
            raise ValueError(erori)

class Validator_participant:

    @staticmethod
    def validare(persoana_id, eveniment_id, repo_persoane, repo_evenimente):
        erori = ""
        persoane = repo_persoane
        dict_persoane = persoane.get_all_keys()
        evenimente = repo_evenimente
        dict_evenimente = evenimente.get_all_keys()
        if persoana_id not in dict_persoane:
            erori+="eveniment inexistent\n"
        if eveniment_id not in dict_evenimente:
            erori+="persoana inexistent\n"
        if len(erori)>0:
            raise ValueError(erori)