from Exceptions.eroare_validare import EroareValidare, EroareRepo

from Domain.Note import Note
from Infrastructura.repo_studenti import Repository

class RepoNote:
    def __init__(self, repo_student_existent, repo_materii, calea_catre_fisierul_cu_note):
        self.__cale_note=calea_catre_fisierul_cu_note
        self.__note = {} #cheia va fi id_nota, Valoarea va fi obiectul Nota
        self.__repo_student = repo_student_existent
        self.__repo_materii = repo_materii
        self.__citeste_toate_notele()

    def __citeste_toate_notele(self):
        with open(self.__cale_note, 'r') as f:
            self.__note={}
            linii=f.readlines()
            for linie in linii:
                linie=linie.strip()
                if linie != "":
                    parti=linie.split(',')
                    id_nota=int(parti[0])
                    id_materie=int(parti[1])
                    id_student=int(parti[2])
                    valoare=float(parti[3])

                    nota=Note(id_nota, id_materie, id_student, valoare)
                    self.__note[id_nota]=nota

    def cauta_nota_dupa_id(self, id_nota):
        """
        Cauta si verifica daca nota coincide cu id ul
        :param id_nota:
        :return:
        raises: EroareRepo cu mesajul "Nota cu acest id nu exista!"
        """
        if id_nota not in self.__note:
            raise EroareRepo("Id inexistent!")
        nota = self.__note[id_nota]
        return nota

    def __scrie_in_fisier(self):
        with open(self.__cale_note, 'w') as f:
            for nota in self.__note.values():
                line = f"{nota.getId()},{nota.getMaterie()},{nota.getStudent()},{nota.getNota()}\n"
                f.write(line)


    def adauga_nota_repo(self,nota):
        """
        Adauga la un student deja existent o nota cu valoarea respectiva
        :param id_student: id studentului caruia i se atribuie nota
        :param id_nota: id notei care se adauga ; folosesc id ca sa pot modifica nota
        :param valoare: valoarea aferenta notei
        :return:
        :raise: in caz ca nota introdusa nu este in intervalul [0,10]
        """

        try:
            id_student = nota.getStudent()
            self.__repo_student.cauta_student_dupa_id(id_student)
        except Exception:
            raise EroareRepo("Studentul nu exista!")

        try:
            id_materie = nota.getMaterie()
            self.__repo_materii.cauta_materie(id_materie)
        except EroareRepo:
            raise EroareRepo(f"Materia cu ID-ul {id_materie} nu exista!")

        id_nota = nota.getId()
        if id_nota in self.__note:
            raise EroareRepo("Exista deja o nota cu acest id!")

        self.__note[id_nota] = nota
        self.__scrie_in_fisier()

    def modifica_nota_repo(self,id_nota,valoare_noua):
        """
        Modifica valoarea unei note existene
        :param id_studet: id studentului caruia i se atribuie nota
        :param id_materie: id materiei aferentei note
        :param id_nota: id notei care se modifica
        :param valoare_noua: valoarea notei care se modifica
        :return:
        :raise: EroareValidare daca id studentului nu exista si daca valoarea notei nu este valida
        """

        if id_nota not in self.__note:
            raise EroareRepo("Nota pe care vrei sa o modifici nu exista!")

        nota = self.__note[id_nota]
        nota.setNota(valoare_noua)
        self.__note[id_nota]=nota
        self.__scrie_in_fisier()

    def get_all_notes(self):
        return list(self.__note.values())


