class Service:

    def __init__(self, repo):
        self.__repo = repo

    def get_dupa_data(self, an, luna, zi):
        """
        functie care returneaza lista cu programari de dupa o anumita data
        """
        return self.__repo.get_after_data(an, luna, zi)
       

    def sortare_data_durata(self, lista):
        """
        functie care sorteaza programarile descrescator dupa data si valoare
        """
        return sorted(lista, key = lambda item: (item.get_an(), item.get_luna(), item.get_zi(), item.get_durata()), reverse = True)

    def functionalitate1(self, an, luna, zi):
        """
        functie care se ocupa de functionalitatea 1
        """
        lista = self.get_dupa_data(an, luna, zi)
        return self.sortare_data_durata(lista)

    def get_lista_nume(self):
        """
        functie care returneaza lista cu numele tuturor pisicilor programate
        """
        return self.__repo.get_lista_nume()

    def medie_durate(self, lista):
        """
        functie care returneaza media duratelor unei programari pt o pisica
        """
        suma = 0
        for programare in lista:
            suma += int(programare.get_durata())
        return suma/len(lista)

    def cauza_frecventa(self, lista):
        """
        functie care returneaza cauza cea mai frecventa pt programari pt o pisica
        """
        rez = {}
        for programare in lista:
            rez[programare.get_cauza()] = 0
        for programare in lista:
            rez[programare.get_cauza()] +=1
        rez = dict(sorted(rez.items(), key=lambda item: item[1], reverse=True))
        return list(rez.keys())[0]

    def interval_maxim(self, lista):
        """
        functie care returneaza intervalul maxim dintre doua programari pt o pisica
        """
        lista = self.sortare_data_durata(lista)
        maxim = 0
        if len(lista) <2:
            return 0
        for i in range(0, len(lista)-1):
            lungime = (int(lista[i].get_an())-int(lista[i+1].get_an()))*365 + (int(lista[i].get_luna())-int(lista[i+1].get_luna()))*31 + int(lista[i].get_zi())-int(lista[i+1].get_zi())
            maxim = max(maxim, lungime)
        return maxim


    def functionalitate2(self):
        """
        functie care se ocupa cu functionalitatea 2
        returneaza un dictionar cu informatiile necesare
        """
        lista = self.get_lista_nume()
        rez = {}
        for nume in lista:
            infos = []
            programari = self.__repo.get_by_nume(nume)
            infos.append(self.medie_durate(programari))
            infos.append(self.cauza_frecventa(programari))
            infos.append(self.interval_maxim(programari))
            rez[nume] = infos
        return rez

            

