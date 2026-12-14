class Note:
    def __init__(self, id_nota, id_materie, id_student, valoare):
        self.__id_nota = id_nota
        self.__id_materie=id_materie

    def getId(self):
        return self.__id_nota

    def getMaterie(self):
        return self.__id_materie

    def getStudent(self):
        return self.__id_student

    def getNota(self):
        return self.__valoare

    def setNota(self, valoare_noua):
        self.__valoare = valoare_noua


