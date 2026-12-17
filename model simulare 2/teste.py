from domain import Programare


class Teste:

    @staticmethod
    def test_get_id():
        programare = Programare(0,0,0,0,0)
        assert programare.get_id() == 0

    @staticmethod
    def test_get_data():
        programare = Programare(0,0,0,0,0)
        assert programare.get_data() == 0

    @staticmethod
    def test_get_nuem():
        programare = Programare(0,0,0,0,0)
        assert programare.get_nume() == 0

    @staticmethod
    def test_get_durata():
        programare = Programare(0,0,0,0,0)
        assert programare.get_durata() == 0

    @staticmethod
    def test_get_cauza():
        programare = Programare(0,0,0,0,0)
        assert programare.get_cauza() == 0

    @staticmethod
    def test_impartire_data():
        programare = Programare(0,"0-0-0",0,0,0)
        assert programare.impartire_data() == ["0","0","0"]

    @staticmethod
    def test_get_an():
        programare = Programare(0,"0-0-0",0,0,0)
        assert programare.get_an() == "0"

    @staticmethod
    def test_get_zi():
        programare = Programare(0,"0-0-0",0,0,0)
        assert programare.get_zi() == "0"

    @staticmethod
    def test_get_luna():
        programare = Programare(0,"0-0-0",0,0,0)
        assert programare.get_luna() == "0"

def teste(self):
    pass

    
    
    