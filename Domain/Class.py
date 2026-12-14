class Class:
    def __init__(self, id, name, teacher):
        self.__id = id
        self.__name = name
        self.__teacher = teacher

    def getId(self):
        return self.__id

    def getName(self):
        return self.__name

    def getTeacher(self):
        return self.__teacher

    def setName(self, name):
        self.__name = name

    def setTeacher(self, teacher):
        self.__teacher = teacher

    def __eq__(self, other):
        return self.__id == other.getId()

    def __str__(self):
        return f"{self.__id}: {self.__name}: {self.__teacher}"