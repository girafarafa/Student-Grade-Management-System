import random

from Domain.Student import Student
from Exceptions.eroare_validare import EroareRepo, EroareValidare


class Service:

    def __init__(self, repo_studenti,validator_student):
        self.__repo_studenti = repo_studenti
        self.__validator_student = validator_student

    def __genereaza_string_random(self,lungime):
        litere="qwertyuiopasdfghjklzxcvbnmQWERTYUIOPASDFGHJKLZXCVBNM"
        rezultat=""
        for i in range(lungime):
            rezultat += random.choice(litere)
        return rezultat

    def __genereaza_id_random(self):
        """Genereaza un ID intre 1 si 1000"""
        return random.randint(1, 1000)

    #functia principala
    def generare_random(self, numar):
        studenti_adaugati = 0
        while studenti_adaugati<numar:
            id_nou = self.__genereaza_id_random()
            nume_familie=self.__genereaza_string_random(5)
            prenume = self.__genereaza_string_random(8)
            nume_nou=nume_familie + " " + prenume
            student=Student(id_nou,nume_nou)

            try:
                self.__validator_student.validare_student(student)
                self.__repo_studenti.adauga_student(student)
                studenti_adaugati += 1
            except Exception as e:
                print(e)

    def adauga_student(self,id_student,name):
        student = Student(id_student,name)
        self.__validator_student.validare_student(student)
        self.__repo_studenti.adauga_student(student)

    def sterge_student(self,id_student,name):
        id_student_sters=int(id_student)
        student  = self.__repo_studenti.cauta_student_dupa_id(id_student_sters)
        if not student.getName() == name:
            raise EroareRepo(f"Studentul cu id {student.getId()} nu corespunde cu numele {name}")
        self.__repo_studenti.sterge_student(student)

    def modifica_nume(self,id_student,name, new_name):
        id_student_modificat=int(id_student)
        student = self.__repo_studenti.cauta_student_dupa_id(id_student_modificat)
        if student.getName().strip().lower() != name.strip().lower():
            raise EroareValidare(f"Numele introdus nu corespunde cu studentul cu ID {id_student}")

        if new_name.strip()=="":
            raise EroareValidare("Numele nou nu poate fi gol!")
        cuvinte = new_name.strip().split()
        if len(cuvinte)<2:
            raise EroareValidare("Numele nou trebuie sa contina cel putin 2 cuvinte(nume si prenume)")
        self.__repo_studenti.modifica_nume(id_student,new_name)

    def cauta_student_dupa_id(self, id_student):
        id_student_cautat = int(id_student)
        return self.__repo_studenti.cauta_student_dupa_id(id_student)

    def get_all_student(self):
        return self.__repo_studenti.get_all_student()
