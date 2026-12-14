from Exceptions.eroare_validare import EroareValidare, EroareRepo
from Domain.Class import Class

class RepoMaterii:

    def __init__(self, calea_catre_fisierul_cu_materii):
        self.__materii={}
        self.__calea_materii=calea_catre_fisierul_cu_materii
        self.__citeste_toate_materiile()

    def __citeste_toate_materiile(self):
        with open(self.__calea_materii,'r') as f:
            self.__materii={}
            linii=f.readlines()
            for linie in linii:
                linie=linie.strip()
                if linie!="":
                    parti=linie.split(',')
                    id_materii=int(parti[0])
                    nume_materie=parti[1]
                    nume_profesor=parti[2]

                    materie=Class(id_materii,nume_materie,nume_profesor)
                    self.__materii[id_materii]=materie

    def __scrie_in_fisier(self):
        with open(self.__calea_materii, 'w') as f:
            for materie in self.__materii.values():
                f.write(f"{materie.getId()},{materie.getName()},{materie.getTeacher()}\n")

    def adauga_materie(self,materie):
        id_materie=materie.getId()
        if id_materie in self.__materii:
            raise EroareRepo("Id existent!")
        self.__materii[id_materie]=materie
        self.__scrie_in_fisier()

    def cauta_materie(self,id_materie):
        if id_materie not in self.__materii:
            raise EroareRepo("Id inexistent!")
        materie=self.__materii[id_materie]
        return materie

    def sterge_materie(self,materie):
        del self.__materii[materie.getId()]
        self.__scrie_in_fisier()

    def modifica_nume_materie(self,materie,nume_nou):
        id_disciplina=materie.getId()
        if id_disciplina not in self.__materii:
            raise EroareValidare("id inexistent!\n")
        self.__materii[id_disciplina].setName(nume_nou)
        self.__scrie_in_fisier()

    def modifica_nume_profesor(self,materie,nume_profesor):
        id_disciplina=materie.getId()
        if id_disciplina not in self.__materii:
            raise EroareValidare("id inexistent!\n")
        self.__materii[id_disciplina].setTeacher(nume_profesor)
        self.__scrie_in_fisier()

    def get_all_materii(self):
        return list(self.__materii.values())