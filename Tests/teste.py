#Teste

import os
import unittest
from Exceptions.eroare_validare import EroareValidare, EroareRepo
from Infrastructura.repo_materii import RepoMaterii
from Infrastructura.repo_note import RepoNote
from Infrastructura.repo_studenti import Repository
from Domain.Class import Class
from Domain.Student import Student
from Validation.validator_student import ValidatorMaterie, ValidatorNota, Validation
from Service.service_materie import ServiceMaterii
from Service.service_note import SerivceNote
from Service.service import Service

FISIER_STUDENTI = "test_studenti_unittest.txt"
FISIER_MATERII = "test_materii_unittest.txt"
FISIER_NOTE = "test_note_unittest.txt"


def goleste_fisiere_test():
    """
    Deschide fisierele in modul 'w' (write), ceea ce sterge tot continutul lor,
    dar fisierul ramane fizic pe disk.
    """
    fisiere = ["test_materii.txt", "test_studenti.txt", "test_note.txt"]
    for nume_fisier in fisiere:
        with open(nume_fisier, "w") as f:
            pass

class TestStudenti(unittest.TestCase):
    def setUp(self):
        goleste_fisiere_test()
        self.repo = Repository("test_studenti.txt")
        self.validator = Validation()
        self.service = Service(self.repo, self.validator)

    def test_adauga_student(self):
        self.service.adauga_student(1, "Ana Popescu")
        self.service.adauga_student(2, "Ion Ionescu")
        self.assertEqual(len(self.service.get_all_student()), 2)
        s1 = self.repo.cauta_student_dupa_id(1)
        self.assertEqual(s1.getName(), "Ana Popescu")

    def test_sterge_student_corect(self):
        self.service.adauga_student(1, "Ana Popescu")
        self.service.sterge_student(1, "Ana Popescu")
        self.assertEqual(len(self.service.get_all_student()), 0)

    def test_modifica_nume_student_corect(self):
        self.service.adauga_student(1, "Ana Popescu")
        self.service.modifica_nume(1, "Ana Popescu", "Ana Maria Popescu")
        s = self.repo.cauta_student_dupa_id(1)
        self.assertEqual(s.getName(), "Ana Maria Popescu")

    def test_generare_random_studenti(self):
        self.service.generare_random(10)
        self.assertEqual(len(self.service.get_all_student()), 10)


class TestMaterii(unittest.TestCase):
    def setUp(self):
        goleste_fisiere_test()
        self.repo = RepoMaterii("test_materii.txt")
        self.validator = ValidatorMaterie()
        self.service = ServiceMaterii(self.repo, self.validator)

    def test_adauga_materie(self):
        self.service.adauga_materie(1, "Matematica", "Popescu Ionescu")
        self.service.adauga_materie(2, "Romana", "Ionescu Popescu")
        self.assertEqual(len(self.service.get_all_materii()), 2)

    def test_sterge_materie_corecta(self):
        self.service.adauga_materie(1, "Matematica", "Popescu Ionescu")
        self.service.sterge_materie(1, "Matematica", "Popescu Ionescu")
        self.assertEqual(len(self.service.get_all_materii()), 0)

    def test_modifica_nume_profesor(self):
        self.service.adauga_materie(1, "Matematica", "Daniel Ionescu")
        self.service.modifica_nume_profesor(1, "Matematica", "Daniel Ionescu", "Daniel Dumitru")
        materie = self.repo.cauta_materie(1)
        self.assertEqual(materie.getTeacher(), "Daniel Dumitru")

class TestNote(unittest.TestCase):

    def setUp(self):
        goleste_fisiere_test()
        self.repo_s = Repository("test_studenti.txt")
        self.repo_m = RepoMaterii("test_materii.txt")

        self.repo_n = RepoNote( self.repo_s, self.repo_m, "test_note.txt")

        self.val = ValidatorNota()
        self.service = SerivceNote(self.repo_n, self.repo_s, self.repo_m, self.val)

        self.s1 = Student(1, "Ion Popescu")
        self.s2 = Student(2, "Ana Ionescu")
        self.repo_s.adauga_student(self.s1)
        self.repo_s.adauga_student(self.s2)
        self.m1 = Class(100, "Mate", "Prof. X")
        self.m2 = Class(101, "Info", "Prof. Y")
        self.repo_m.adauga_materie(self.m1)
        self.repo_m.adauga_materie(self.m2)

    def test_adauga_nota(self):
        self.service.adauga_nota(1, 100, 1, 9.50)
        nota_gasita = self.repo_n.cauta_nota_dupa_id(1)
        self.assertEqual(nota_gasita.getNota(), 9.50)


    def test_raport_top_k_conexiuni(self):
        self.service.adauga_nota(1, 100, 1, 10.0)
        self.service.adauga_nota(2, 101, 1, 9.0)
        self.service.adauga_nota(3, 100, 1, 8.0)
        self.service.adauga_nota(4, 101, 2, 7.0)

        raport = self.service.raport_top_k_conexiuni(K=1)

        self.assertEqual(len(raport), 1)
        self.assertEqual(raport[0]['nume_student'], "Ion Popescu")
        self.assertEqual(raport[0]['conectat'], "DA")



if __name__ == "__main__":
    unittest.main()
