class Student:
    def __init__(self, id, name):
        self.__id = id
        self.__name = name

    def getId(self):
        return self.__id

    def getName(self):
        return self.__name

    def setName(self, name):
        self.__name = name

    def __eq__(self, other):
        return self.__id == other.getId()

    def __str__(self):
        return f"{self.__id}: {self.__name}"

    def __lt__(self, other):
        return self.__id < other.getId()


class StudentNotaDTO:
    def __init__(self, nume_student, valoare_nota):
        self.__nume_student = nume_student
        self.__valoare_nota = valoare_nota

    def get_nume(self):
        return self.__nume_student

    def get_nota(self):
        return self.__valoare_nota

    def __str__(self):
        return f"Student: {self.__nume_student} | Nota: {self.__valoare_nota}"