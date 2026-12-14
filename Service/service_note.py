from Domain.Note import Note
from Domain.Student import StudentNotaDTO
from Exceptions.eroare_validare import EroareRepo, EroareValidare

class SerivceNote:
    def __init__(self, repo_note,repo_studenti,repo_materii, validator):
        self.__repo_note = repo_note
        self.__repo_studenti = repo_studenti
        self.__repo_materii = repo_materii
        self.__validator = validator

    def adauga_nota(self, id_nota, id_materie, id_student, valoare):

        nota = Note(id_nota, id_materie, id_student, valoare)
        self.__validator.validare_nota(nota)
        self.__repo_note.adauga_nota_repo(nota)

    def modifica_nota(self, id_nota, valoare):

        if valoare<=0 or valoare>10:
            raise EroareValidare("Nota trebuie sa fie intre 1 si 10")
        self.__repo_note.modifica_nota_repo(id_nota, valoare)

    def get_all_student(self):
        return self.__repo_note.get_all_student()

    def get_situatie_student(self, id_student):
        """
        returneaza un dictionar cu situatia scolara a studentului
        :return:
        {
            "nume_student":Str
            "situatie": { Nume Materie : [lista note],..}
        }
        """
        student = self.__repo_studenti.cauta_student_dupa_id(id_student)
        toate_notele = self.__repo_note.get_all_notes()
        situatie_materii = {}

        for nota in toate_notele:
            if nota.getStudent() == id_student:

                id_materie = nota.getMaterie()
                materie= self.__repo_materii.cauta_materie(id_materie)
                nume_materie = materie.getName()
                valoare_nota= nota.getNota()

                if nume_materie not in situatie_materii:
                    situatie_materii[nume_materie]=[]

                situatie_materii[nume_materie].append(valoare_nota)

        return{
            "nume" : student.getName(),
            "id" : id_student,
            "situatie" : situatie_materii
        }

    def get_situatie_materie(self, id_materie):
        """
        Returneaza raportul pentru o materie data.
        Structura returnata:
        {
            "nume_materie": Str,
            "profesor": Str,
            "studenti": [
                { "nume_student": Str, "note": [float, float...] },
                ...
            ]
        }
        """
        materie = self.__repo_materii.cauta_materie(id_materie)
        toate_notele = self.__repo_note.get_all_notes()
        note_pe_studenti = {}

        for nota in toate_notele:
            if nota.getMaterie() == id_materie:
                id_stud = nota.getStudent()
                valoare = nota.getNota()

                if id_stud not in note_pe_studenti:
                    note_pe_studenti[id_stud] = []
                note_pe_studenti[id_stud].append(valoare)

        lista_studenti_cu_note = []

        for id_stud, lista_note in note_pe_studenti.items():
            student_obj = self.__repo_studenti.cauta_student_dupa_id(id_stud)
            detalii_student = {
                "nume_student": student_obj.getName(),
                "note": lista_note
            }
            lista_studenti_cu_note.append(detalii_student)

        return {
            "nume_materie": materie.getName(),
            "profesor": materie.getTeacher(),
            "studenti": lista_studenti_cu_note
        }


    def get_situatie_bruta(self, id_materie):
        """
        Returneaza o lista de dictionare
        [ {"nume": "Ion", "nota": 10}, {"nume": "Ana", "nota": 9} ... ]
        :param id_materie: id ul materie
        """

        self.__repo_materii.cauta_materie(id_materie)
        toate_notele = self.__repo_note.get_all_notes()
        lista_rezultat=[]

        for nota in toate_notele:
            if nota.getMaterie() == id_materie:
                id_student = nota.getStudent()
                student=self.__repo_studenti.cauta_student_dupa_id(id_student)
                nume_student = student.getName()
                valoare_nota= nota.getNota()

                dto = StudentNotaDTO(nume_student, valoare_nota)
                lista_rezultat.append(dto)

        return lista_rezultat

    def get_studenti_ordonati(self, id_materie):
        lista=self.get_situatie_bruta(id_materie)
        lista_sortata=sorted(lista, key=lambda x: (-x.get_nota(), x.get_nume()))

    def get_top_media(self):
        """
        :return:o lista cu primi 20% studenti ordonati dupa media generala
        rezultat:  [ {"nume": "Ion", "media": 9.5}, ... ]
        """

        toate_notele = self.__repo_note.get_all_notes()
        note_per_student={}

        for nota in toate_notele:
            s_id=nota.getStudent()
            valoare=nota.getNota()

            if s_id not in note_per_student:
                note_per_student[s_id]=[]
            note_per_student[s_id].append(valoare)

        #calculez media
        lista_medii=[]
        for s_id, lista_notes in note_per_student.items():
            media=sum(lista_notes)/len(lista_notes)
            student_obj=self.__repo_studenti.cauta_student_dupa_id(s_id)
            nume=student_obj.getName()
            lista_medii.append({
                "nume": nume,
                "media": media
            })

        #sortez descrescator dupa medie
        #reverse=True -> vreau de la mare la mic
        lista_sortata=sorted(lista_medii, key=lambda x: x['media'], reverse=True)

        total_studenti=len(lista_sortata)
        numar_top=int(total_studenti*0.2)

        return lista_sortata[:numar_top]


    def raport_top_k_conexiuni(self, K):
        """
        Generează un raport care afișează dacă fiecare student din top k (dupa numar note)
        are o nota cu fiecare materie din top k.
        """
        toate_notele = self.__repo_note.get_all_notes()

        student_conexiuni = {}
        materie_conexiuni = {}
        matrice_conexiune = set()

        for nota in toate_notele:
            s_id = nota.getStudent()
            m_id = nota.getMaterie()

            if s_id in student_conexiuni:
                student_conexiuni[s_id] += 1
            else:
                student_conexiuni[s_id] = 1

            if m_id in materie_conexiuni:
                materie_conexiuni[m_id] += 1
            else:
                materie_conexiuni[m_id] = 1

            matrice_conexiune.add((s_id, m_id))

        top_k_studenti_ids = sorted(
            student_conexiuni.items(),
            key=lambda item: item[1],
            reverse=True
        )[:K]

        top_k_materii_ids = sorted(
            materie_conexiuni.items(),
            key=lambda item: item[1],
            reverse=True
        )[:K]

        raport_final = []

        for s_id, s_count in top_k_studenti_ids:
            nume_student = self.__repo_studenti.cauta_student_dupa_id(s_id).getName()

            for m_id, m_count in top_k_materii_ids:
                nume_materie = self.__repo_materii.cauta_materie(m_id).getName()

                este_conectat = (s_id, m_id) in matrice_conexiune

                raport_final.append({
                    "id_s": s_id,
                    "nume_student": nume_student,
                    "nume_materie": nume_materie,
                    "conectat": "DA" if este_conectat else "NU"
                })

        return raport_final
