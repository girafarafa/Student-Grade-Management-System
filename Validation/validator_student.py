from Exceptions.eroare_validare import EroareValidare
class Validation:
    def validare_student(self, student):
        erori=""
        if student.getId()<0:
            erori+="id invalid!\n"

        nume=student.getName().strip()
        if student.getName()=="":
            erori+="name invalid!\n"
        else:
            cuvinte=nume.split()
            if len(cuvinte)<2:
                erori+="Numele trebuie sa contina cel putin 2 cuvinte(nume si prenume)\n "
        if len(erori)>0:
            raise EroareValidare(erori)

class ValidatorMaterie:
        def validare_materie(self, materie):
            """
            Validează atributele unei materii:
            - id-ul trebuie să fie pozitiv
            - numele materiei nu poate fi gol
            - profesorul trebuie să aibă cel puțin două cuvinte (nume și prenume)
            """
            erori = ""
            if materie.getId() <= 0:
                erori += "ID invalid!\n"

            nume_materie = materie.getName().strip()
            if nume_materie == "":
                erori += "Numele materiei nu poate fi gol!\n"

            profesor = materie.getTeacher().strip()
            if profesor == "":
                erori += "Numele profesorului nu poate fi gol!\n"
            else:
                cuvinte = profesor.split()
                if len(cuvinte) < 2:
                    erori += "Numele profesorului trebuie să conțină cel puțin două cuvinte!\n"

            if len(erori) > 0:
                raise EroareValidare(erori)

class ValidatorNota:
    def validare_nota(self, nota):
        """
        Valideaza atributele unei note:
        - id ul trebuie sa fie pozitiv
        - valoarea notei sa fie din [0,10]
        """
        erori = ""
        if int(nota.getId()) <= 0:
            erori += "id invalid!\n"

        valoare = float(nota.getNota())
        if valoare<0 or valoare>10:
            erori += "Valoarea notei nu poate fi mai mica decat 0 sau mai mare de 10\n"

        if len(erori)>0:
            raise EroareValidare(erori)



