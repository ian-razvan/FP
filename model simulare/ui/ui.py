class Ui:

    def __init__(self, service):
        self.__srv = service

    def parse(self, val, tip):
        """
        functie pt parsare
        """
        try:
            val = tip(val)
            return val
        except Exception as e:
            print("Valoarea invalida!")
            return None

    def run(self):
        """
        meniu
        """
        while True:
            print("""
            1. Salvarea materialelor cu valoarea mai mare decat cea specificata
            2. Efectuarea unei vanzari
            0. Iesire din aplicatie
            """)
            comanda = input("Alege o comanda: ").strip()
            match comanda:
                case "1":
                    valoare = input("Introdu valoarea dorita: ").strip()    
                    valoare = self.parse(valoare, float)
                    if valoare != None:
                        self.__srv.functionalitate1(valoare)
                case "2":
                    id_vanzare = input("Introdu idul vanzarii: ")
                    id = input("Introdu codul unui material: ")
                    cantitate = input("Introdu cantitatea dorita: ")
                    cantitate = self.parse(cantitate, int)
                    if cantitate != None:
                        if self.__srv.functionalitate2(id_vanzare, id, cantitate):
                            print("Vanzarea este posibila!")
                        else:
                            print("Vanzarea nu este posibila!")
                case "0":
                    return 
                case _:
                    print("Comanda invalida!")