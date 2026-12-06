import random

class Ui:

    def __init__(self, srv1, srv2, srv3):
        self.__srv1 = srv1 #service persoane
        self.__srv2 = srv2 #service evenimente
        self.__srv3 = srv3 #service participare

    def print_persoane(self):
        lista = self.__srv1.get_all_obiecte()
        for i in lista:
            print(i)

    def print_evenimente(self):
        lista = self.__srv2.get_all_obiecte()
        for i in lista:
            print(i)

    def print_participare(self):
        lista = self.__srv3.get_shown()
        for i in lista:
            print(i)

    def print_raport3(self, dict):
        cheie = list(dict.keys())
        for i in cheie:
            print(f"{cheie.get_descriere()}, numar participanti: {dict[cheie]}")

    def parse_timp(self, timp):
        try:
            ora = timp.split(":")
            if len(ora) != 2:
                return None
            ora_h = int(ora[0])
            ora_m = int(ora[1])
        except (ValueError, TypeError):
            return None

        if not (0 <= ora_h <= 23 and 0 <= ora_m <= 59):
            return None
        return 1

    def citire_timp(self):
        timp = input("Introdu ora la care incepe evenimentul(hh:mm): ")
        while self.parse_timp(timp) is None:
            timp = input("Ora introdusa nu este valida! Introdu alta ora(hh:mm): ")
        return timp

    def parse_data(self, data):
        try:
            date = data.split("/")
            if len(date) != 2:
                return None
            zi = int(date[0])
            luna = int(date[1])
        except (ValueError, TypeError):
            return None

        if not (1 <= zi <= 31 and 1 <= luna <= 12):
            return None
        return 1

    def citire_data(self):
        data = input("Introdu data in care va avea loc evenimentul(dd/mm): ")
        while self.parse_data(data) is None:
            data = input("Data introdusa nu este valida! Introdu alta(dd/mm): ")
        return data

    def id_generator(self):
        return 'P'.join(random.choice('1234567890') for _ in range(3))

    def nume_generator(self):
        return ''.join(random.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(6))

    def adresa_generator(self):
        orase = ['cluj', 'baia mare', 'bistrita', 'bucuresti']
        index = random.randint(0,3)
        return orase[index]
    
    def meniu(self):
        while True:
            print("""
                1 - adaugare persoane/evenimente
                2 - stergere persoane/evenimente
                3 - modificare persoane/evenimente
                4 - cautare persoane/evenimente
                5 - raportare
                print - print
                x - genereaza aleatoriu
                0 - iesirea din aplicatie
                """)
            self.__comanda = input("Alege o comanda: ").strip()
            match self.__comanda:
                case "1":
                    self.meniu_add()
                case "2":
                    self.meniu_sterge()
                case "3":
                    self.meniu_modificare()
                case "4":
                    self.meniu_cautare()
                case "5":
                    self.meniu_raportare()
                case "print":
                    alegere = input("Ce lista vrei sa afisezi?(evenimente, persoane sau inscrierile) ").lower().strip()
                    match alegere:
                        case "persoane":
                            self.print_persoane()
                        case "evenimente":
                            self.print_evenimente()
                        case "inscrierile":
                            self.print_participare()
                        case _:
                            print("Poti afisa doar persoane sau evenimente")
                case "x":
                    size = random.randrange(1,10)
                    for i in range(size):
                        id_persoana = self.id_generator()
                        nume_persoana = self.nume_generator()
                        adresa_persoana = self.adresa_generator()
                        self.__srv1.adauga(id_persoana, nume_persoana, adresa_persoana)
                case "0":
                    print("Salut!")
                    return
                case _:
                    print("comanda invalida!")

    def meniu_add(self):
        while True:
            print("""
                Ce vrei sa adaugi?
                1 - persoane
                2 - evenimente
                3 - inscriere
                0 - introace-te la meniu
                """)
            comanda = input("Alege o comanda: ").strip().lower()
            match comanda:
                case "1":
                    id = input("Introdu Id: ")
                    nume = input("Introdu nume: ")
                    adresa = input("Introdu adresa: ")
                    self.__srv1.adauga(id, nume, adresa)
                case "2":
                    id = input("Introdu Id: ")
                    descriere = input("Introdu descriere evenimentului: ")
                    timp = self.citire_timp()
                    data = self.citire_data()
                    self.__srv2.adauga(id,timp,data,descriere)
                case "3":
                    id_persoana = input("Introdu idul unei persaone: ")
                    id_eveniment = input("Introdu idul unui eveniment:")
                    self.__srv3.adauga(id_persoana, id_eveniment)
                case "0":
                    break
                case _: print("Comanda invalida!")

    def meniu_sterge(self):
        while True:
            print("""
                Ce vrei sa stergi?
                1 - persoane
                2 - evenimente
                3 - inscriere
                0 - introace-te la meniu
                """)
            comanda = input("Alege o comanda: ").strip().lower()
            match comanda:
                case "1":
                    id = input("Introdu Id: ")
                    self.__srv1.sterge(id)
                case "2":
                    id = input("Introdu Id: ")
                    self.__srv2.sterge(id)
                case "3":
                    id_persoana = input("Introdu idul unei persaone: ")
                    id_eveniment = input("Introdu idul unui eveniment:")
                    self.__srv3.sterge(id_persoana, id_eveniment)
                case "0":
                    break
                case _: print("Comanda invalida!")

    def meniu_modificare(self):
        while True:
            print("""
                Ce vrei sa modifici?
                1 - persoane
                2 - evenimente
                0 - introace-te la meniu
                """)
            comanda = input("Alege o comanda: ").strip().lower()
            match comanda:
                case "1":
                    pass
                case "2":
                    pass
                case "0":
                    break
                case _: print("Comanda invalida!")

    def meniu_cautare(self):
        while True:
            print("""
                Ce vrei sa cauti?
                1 - persoane
                2 - evenimente
                0 - introace-te la meniu
                """)
            comanda = input("Alege o comanda: ").strip().lower()
            match comanda:
                case "1":
                    id = input("Introdu Id: ")
                    print(self.__srv1.cautare(id))
                case "2":
                    id = input("Introdu Id: ")
                    print(self.__srv2.cautare(id))
                case "0":
                    break
                case _: print("Comanda invalida!")

    def meniu_raportare(self):
        while True:
            print("""
                Ce vrei sa raportezi?
                1 - lista de evenimente la care participa o persoana, ordonata alfabetic dupa descriere, dupa data
                2 - persoane participante la cele mai multe evenimente
                3 - top evenimente cu cei mai multi participanti
                4 - lista de persoane care participa la un eveniment, ordonata alfabetic dupa nume
                0 - introace-te la meniu
                """)
            comanda = input("Alege o comanda: ").strip().lower()
            match comanda:
                case "1":
                    id = input("Introdu Id persoana: ")
                    persoana = self.__srv1.cautare(id)
                    if persoana != None:
                        print(f"Persoana {persoana} participa la evenimentele: \n")
                        rez = self.__srv3.sort_descriere(id)
                        for i in rez:
                            print(i)
                case "2":
                    print(self.__srv3.get_max())
                case "3":
                    print(self.__srv3.sorted_evenimente())
                case "4":
                    id = input("Introdu Id eveniment: ")
                    eveniment = self.__srv2.cautare(id)
                    if eveniment != None:
                        print(f"La evenimentul {eveniment} participa persoanele: \n")
                        rez = self.__srv3.sort_nume(id)
                        for i in rez:
                            print(i)
                case "0":
                    break
                case _: print("Comanda invalida!")
