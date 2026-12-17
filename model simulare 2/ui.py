

class Ui:

    def __init__(self, service):
        self.__srv = service

    def parse_date(self, val):
        """
        functie pt parsarea anului/ lunii/ zilei
        """
        try:
            val = int(val)
            return val
        except Exception:
            return None

    def citire_data(self):
        """
        functie pt citirea datelor
        """
        data = input("Introdu o data(yyyy-mm-dd): ").strip()
        parti = data.split("-")
        while True:
            if len(parti) == 3:
                parti[0] = self.parse_date(parti[0])
                parti[1] = self.parse_date(parti[1])
                parti[2] = self.parse_date(parti[2])
                if parti[0] != None and parti[1] != None and parti[2] != None:
                    if 1000<=parti[0]<=9999 and 1<=parti[1]<=12 and 1<=parti[2]<=31:
                        return data
            data = input("Data invalida! Introdu o data(yyyy-mm-dd): ").strip()
            parti = data.split("-")

    def afisare_programari(self, lista):
        """
        functie pt afisarea programarilor
        """
        for programare in lista:
            print(programare.get_id() + "," + programare.get_data() + "," + programare.get_nume() + "," + programare.get_cauza() + "," + str(programare.get_durata()))

    def afisare_pisici(self, rez):
        for i in rez:
            print(f"{i}:{rez[i][0]},{rez[i][1]},{rez[i][2]}")

    def run(self):
        while True:
            print("""
            1. Afisaza toate programarile dupa o anumita data
            2. Afiseaza pentru fiecare pisica durata medie a unui consult, cea mai frecventa cauza, intervalul maxim dintre doua programari
            0. Iesirea din aplicatie
            """)
            comanda = input("Alege o comanda: ").strip()
            match comanda:
                case "1":
                    data = self.citire_data()
                    parti = data.split("-")
                    an = parti[0]
                    luna = parti[1]
                    zi = parti[2]
                    lista = self.__srv.functionalitate1(an, luna, zi)
                    self.afisare_programari(lista)
                case "2":
                    rez = self.__srv.functionalitate2()
                    self.afisare_pisici(rez)
                case "0":
                    return
                case _:
                    print("Comanda invalida!")