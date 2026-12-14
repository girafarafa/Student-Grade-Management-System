#Interfata
from Exceptions.eroare_validare import EroareValidare, EroareRepo
from Service.service import Service

class Interfata:

    def __init__(self,service,service_materie, service_note):
        self.__service=service
        self.__service_materii=service_materie
        self.__service_note=service_note
        self.__comenzi_studenti={
            "R": self.__ui__generare_random,
            "1": self.__adauga_student_ui,
            "2": self.__sterge_student_ui,
            "3": self.__modifica_nume_ui,
            "4": self.__adauga_nota_ui,
            "5": self.__modifica_nota_ui,
            "6": self.__ui__raport__complex,
            "7": self.__ui_top_20_studenti,
            "8": self.__ui_legaturi

        }
        self.__comenzi_materii={
            "1": self.__adauga_materie_ui,
            "2": self.__sterge_materie_ui,
            "3": self.__modifica_nume_materie_ui,
            "4": self.__modifica_nume_profesor_ui,
            "P": self.__afiseaza_materii_ui
        }

#---------------------------STUDENTI-----------------------
    def __afiseaza_studenti_ui(self):
        lista=self.__service.get_all_student()
        if len(lista)==0:
            print("Nu a fost introdus niciun student\n")
            return
        for student in lista:
            print(f"{student.getId()}. {student.getName().title()}")

    def __adauga_student_ui(self):
        try:
            print("Introduceti datele studentului\n")
            id_student = int(input("ID: "))
            nume=input("Nume si prenume: ")
            self.__service.adauga_student(id_student, nume)
            print("Student adaugat cu succes!")
        except EroareRepo as e:
            print(e)
        except EroareValidare as e:
            print(e)

    def __sterge_student_ui(self):
        try:
            print("Introduceti datele studentului\n")
            id_student = int(input("ID: "))
            nume=input("Nume si prenume: ")
            self.__service.sterge_student(id_student, nume)
            print("Student sterge cu succes!")
        except EroareRepo as e:
            print(e)
        except EroareValidare as e:
            print(e)

    def __modifica_nume_ui(self):
        try:
            print("Introduceti datele studentului\n")
            id_student = int(input("ID: "))
            nume=input("Nume si prenume initial: ")
            nume_nou=input("Nume si prenume nou de inlocuit: ")
            self.__service.modifica_nume(id_student,nume, nume_nou)
            print("Numele a fost modificat cu succes!")
        except EroareRepo as e:
            print(e)
        except EroareValidare as e:
            print(e)

    def __adauga_nota_ui(self):
        try:
            print("Introduceti datele\n")
            id_nota = input("ID Nota (unic): ")
            id_student = int(input("ID Student: "))
            id_materie = int(input("ID Materie: "))
            valoare = float(input("Valoarea notei: "))

            self.__service_note.adauga_nota(id_nota, id_materie, id_student, valoare)
            print("Nota a fost adaugata cu succes!")

        except EroareValidare as e:
            print(e)
        except EroareRepo as e:
            print(e)
        except ValueError:
            print("ID-ul studentului/materiei si nota trebuie sa fie numere!")

    def __modifica_nota_ui(self):
        try:
            print("Introduceti datele\n")
            id_nota = input("ID Nota de modificat: ")
            valoare_noua = float(input("Valoarea noua: "))

            self.__service_note.modifica_nota(id_nota, valoare_noua)

            print("Nota a fost modificata cu succes!")

        except EroareValidare as e:
            print(f"Eroare Validare: {e}")
        except EroareRepo as e:
            print(f"Eroare Repository: {e}")
        except ValueError:
            print("Eroare UI: Valoarea notei trebuie sa fie un numar!")

    def __afiseaza_situatie_student_ui(self):
        try:
            print("\n--- Cautare Situatie Student ---")
            id_student = int(input("Introduceti ID-ul studentului: "))
            rezultat = self.__service_note.get_situatie_student(id_student)

            print(f"\nStudent: {rezultat['nume']} (ID: {rezultat['id']})")
            print("-" * 30)

            situatie = rezultat['situatie']
            if len(situatie) == 0:
                print("Studentul nu are nicio nota asignata.")
            else:
                for nume_materie, lista_note in situatie.items():
                    note_str = ", ".join(str(n) for n in lista_note)
                    print(f"{nume_materie}: {note_str}")
            print("-" * 30)

        except EroareRepo as e:
            print(f"Eroare: {e}")
        except ValueError:
            print("ID-ul trebuie sa fie numeric!")

    def __ui__generare_random(self):
        try:
            nr= int(input("Cati studenti generam? "))
            self.__service.generare_random(nr)
            print(f"S-au generat {nr} studenti!")

        except ValueError:
            print("Trebuie sa introduci un numar intreg!")

    def __ui__raport__complex(self):
        try:
            print("\n--- Clasament Materie (Nota + Nume) ---")
            id_materie = int(input("Introduceti ID-ul Materie: "))

            lista=self.__service_note.get_studenti_ordonati(id_materie)
            if len(lista) == 0:
                print("Nu exista note la aceasta materie. ")

            print(f"\n{'Nume Student':<25} | {'Nota':<5}")
            print("-" * 35)

            for intrare in lista:
                print(f"{intrare['nume']:<25} | {intrare['nota']:<5}")

        except ValueError:
            print("ID-ul trebuie sa fie numeric!")

        except Exception as ex:
            print(f"Eroare: {ex}")

    def __ui_top_20_studenti(self):
        try:
            print("\n--- Top 20% Studenti dupa Medie ---")
            lista = self.__service_note.get_top_20_media()

            if len(lista) == 0:
                print("Nu exista suficienti studenti cu note pentru a genera topul.")
                return
            print(f"{'Nume Student':<25} | {'Media':<10}")
            print("-" * 40)
            for item in lista:
                print(f"{item['nume']:<25} | {item['media']:<10.2f}")

        except Exception as e:
            print(f"Eroare: {e}")

#-----------------------------------MATERII-----------
    def __afiseaza_materii_ui(self):
        lista=self.__service_materii.get_all_materii()
        if len(lista)==0:
            print("Nu a fost introdusa nicio materie\n")
            return
        for materii in lista:
            print(f"{materii.getId()}. {materii.getName().title()} - {materii.getTeacher().title()} ")

    def __adauga_materie_ui(self):
        try:
            print("Introduceti datele materiei\n")
            id_materii = int(input("ID: "))
            nume=input("Nume materie: ")
            profesor=input("Profesor: ")
            self.__service_materii.adauga_materie(id_materii, nume, profesor)
            print("Materia adaugat cu succes!")
        except EroareRepo as e:
            # Aici prindem eroarea "Id existent!" si o afisam frumos
            print(e)
        except EroareValidare as e:
            print(e)

    def __sterge_materie_ui(self):
        try:
            print("Introduceti datele materiei\n")
            id_materii = int(input("ID: "))
            nume=input("Nume materie: ")
            profesor=input("Profesor: ")
            self.__service_materii.sterge_materie(id_materii, nume, profesor)
            print("Materia sterge cu succes!")
        except EroareRepo as e:
            print(e)
        except EroareValidare as e:
            print(e)

    def __modifica_nume_materie_ui(self):
        try:
            print("Introduceti datele materiei\n")
            id_materii = int(input("ID: "))
            nume=input("Nume materie: ")
            profesor=input("Profesor: ")
            nume_nou=input("Nume nou de inlocuit: ")
            self.__service_materii.modifica_nume_materie(id_materii, nume, profesor, nume_nou)
            print("Numele a fost modificat cu succes!")
        except EroareRepo as e:
            print(e)
        except EroareValidare as e:
            print(e)

    def __modifica_nume_profesor_ui(self):
        try:
            print("Introduceti datele materiei\n")
            id_materii = int(input("ID: "))
            nume=input("Nume materie: ")
            profesor=input("Profesor: ")
            nume_nou=input("Nume profesor cu care sa inlocuiesc: ")
            self.__service_materii.modifica_nume_profesor(id_materii, nume, profesor, nume_nou)
            print("Numele profesorului a fost modificat cu succes!")
        except EroareRepo as e:
            print(e)
        except EroareValidare as e:
            print(e)

    def __afiseaza_situatie_materie_ui(self):
        try:
            print("\n--- Raport Materie ---")
            id_materie = int(input("Introduceti ID-ul materiei: "))
            rezultat = self.__service_note.get_situatie_materie(id_materie)

            print(f"\nMaterie: {rezultat['nume_materie']} (ID: {id_materie})")
            print(f"Profesor: {rezultat['profesor']}")
            print("-" * 40)

            studenti = rezultat['studenti']
            if len(studenti) == 0:
                print("Nu exista note inregistrate la aceasta materie.")
            else:
                print(f"{'Nume Elev':<20} | {'Note'}")
                print("-" * 40)

                for item in studenti:
                    nume = item['nume_student']
                    # Convertim lista de note in string virgula
                    note_str = ", ".join(str(n) for n in item['note'])
                    print(f"{nume:<20} | {note_str}")

            print("-" * 40)

        except EroareRepo as e:
            print(f"Eroare: {e}")
        except ValueError:
            print("ID-ul trebuie sa fie numeric!")

    def __ui_legaturi(self):
        try:
            k = int(input("\nIntroduceti K: "))
            raport=self.__service_note.raport_top_k_conexiuni(k)

            print(f"\n--- Raport Top {k} Conexiuni (Student vs Materie) ---")
            print(f"{'Student':<20} | {'Materie':<20} | {'Conexiune'}")
            print("-" * 55)

            for item in raport:
                print(f"{item['nume_student']:<20} | {item['nume_materie']:<20} | {item['conectat']}")

            print("-" * 55)

        except EroareRepo as e:
            print(e)
        except ValueError:
            print("Eroare: K trebuie să fie un număr întreg.")

#--------------------------Meniu---------------------
    def meniu_principal(self):
        print(
            "\n======MENIU PRINCIPAL======"
            "\n1. Lucreaza cu STUDENTI"
            "\n2. Lucreaza cu MATERIE"
            "\nE. Exit"
        )

    def meniu_studenti(self):
        print(
            "\n======Meniu Studenti======"
              "\nR. Genereaza random studenti"
              "\n1. Adauga student"
              "\n2. Sterge student"
              "\n3. Modifica nume student"
              "\n4. Adauga nota la un student"
              "\n5. Modifica nota unui student"
              "\n6. Lista de studenți și notele lor la o disciplină dată, ordonat: alfabetic după nume, după notă"
              "\n7. Primi 20% din studenți ordonat dupa media notelor la toate disciplinele"
              "\n8. Legaturi"
              "\nA. Afiseaza lista de studenti"
              "\nP. Afisare date student"
              "\nE. Revenire la meniul principal"
        )

    def meniu_materii(self):
        print(
            "\n======Meniu Materii======"
            "\n1. Adauga materie"
            "\n2. Sterge materie"
            "\n3. Modifica nume materie"
            "\n4. Modifica profesor disciplina"
            "\nP. Afisare lista materii"
            "\nA. Afisare o materie si lista notelor aferente"
            "\nE. Revenire la meniul principal"

        )

    def run(self):
        print("BUN VENIT!")
        while True:

            self.meniu_principal()
            opt=input("Alege optiunea: ")
            if opt.upper()=="E":
                print("La revere!")
                return

            elif opt=="1":
                self.meniu_studenti()
                while True:
                    comanda = input("Alegeti comanda: ").strip().upper()
                    if comanda == "E":
                        break
                    elif comanda == "A":
                        self.__afiseaza_studenti_ui()
                    elif comanda == "R":
                        self.__ui__generare_random()
                    elif comanda == "P":
                        self.__afiseaza_situatie_student_ui()
                    elif comanda in self.__comenzi_studenti:
                        self.__comenzi_studenti[comanda]()
                    else:
                        print("Comanda invalida!")

            elif opt=="2":
                self.meniu_materii()
                while True:
                    comanda = input("Alege comanda: ").strip().upper()
                    if comanda == "E":
                        break
                    elif comanda == "P":
                        self.__afiseaza_materii_ui()
                    elif comanda == "A":
                        self.__afiseaza_situatie_materie_ui()
                    elif comanda in self.__comenzi_materii:
                        self.__comenzi_materii[comanda]()
                    else:
                        print("Comanda invalida!")

            else:
                print("Comanda invalida!")



