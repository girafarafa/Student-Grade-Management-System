from Exceptions.eroare_validare import EroareValidare, EroareRepo
from   Domain.Student import Student

class Repository:
    def __init__(self, calea_catre_fisierul_cu_studenti):
        self.__calea_studenti=calea_catre_fisierul_cu_studenti
        self.__studenti={}
        self.__citeste_toti_studenti_din_fisier()

    def __citeste_toti_studenti_din_fisier(self):
        with open(self.__calea_studenti,'r') as f:
            self.__studenti={}
            linii=f.readlines()
            for linie in linii:
                linie=linie.strip()
                if linie != "":
                    parti=linie.split(',')
                    id_student=int(parti[0])
                    nume=parti[1]
                    student=Student(id_student, nume)
                    self.__studenti[id_student]=student

    def __scrie_in_fisier(self):
        with open(self.__calea_studenti,'w') as f:
            for student in self.__studenti.values():
                f.write(f"{student.getId()},{student.getName()}\n")

    def cauta_student_dupa_id(self,id_student):
        """
        Cauta si verifica daca numele studentului conicide cu id ul
        :param id_student:
        :param nume:
        :return:-
        raises: EroareRepo cu mesajul "Numele nu corespunde cu id student!"
        """
        if int(id_student) not in self.__studenti:
            raise EroareRepo("Id inexistent!")
        student=self.__studenti[id_student]
        return student

    def adauga_student(self,student):
        """
        adauga un student in repository
        :param student: studentul care este adaugat
        :return: -
        :raises: EroareRepo cu mesajul id existent!\n daca exista deja un student cu acelasi id
        """
        id_student = student.getId()
        if id_student in self.__studenti:
            raise EroareValidare("id existent!\n")
        self.__studenti[id_student]=student #creare cheie in dictionar
        self.__scrie_in_fisier()

    def sterge_student(self,student):
        """
        sterge un student din repository
        :param student: studentul care trebuie sters
        :return: -
        raises: EroareRepo cu mesajul id inexistent!
        """
        del self.__studenti[student.getId()]
        self.__scrie_in_fisier()

    def modifica_nume(self,id_student, nume_nou):
        """

        :param id_student:
        :param nume_nou:
        :return:
        """
        if int(id_student ) not in self.__studenti:
            raise EroareValidare("id inexistent!\n")
        self.__studenti[id_student].setName(nume_nou)
        self.__scrie_in_fisier()


    def get_all_student(self):
        return list(self.__studenti.values())

    def __len__(self):
        self.__citeste_toti_studenti_din_fisier()
        return len(self.__studenti)

