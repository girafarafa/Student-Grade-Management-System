from Domain.Class import Class
from Exceptions.eroare_validare import EroareRepo,EroareValidare

class ServiceMaterii:

    def __init__(self,repo_materii,validator_materii):
        self.__repo_materii = repo_materii
        self.__validator_materii = validator_materii

    def adauga_materie(self,id_materie,nume,profesor):
        id_materie_nou=int(id_materie)
        materie=Class(id_materie_nou,nume,profesor)
        self.__validator_materii.validare_materie(materie)
        self.__repo_materii.adauga_materie(materie)

    def sterge_materie(self,id_materie,nume,profesor):
        id_materie_sters=int(id_materie)
        materie = self.__repo_materii.cauta_materie(id_materie_sters)
        if materie.getName().strip().lower() != nume.strip().lower() or materie.getTeacher().strip().lower() != profesor.strip().lower():
            raise EroareValidare(f"Materia cu id {materie.getId()} nu corespunde cu "f"numele '{nume}' și profesorul '{profesor}'.")
        self.__repo_materii.sterge_materie(materie)


    def modifica_nume_materie(self,id_materie,nume,profesor,nume_nou):
        id_materie_modificat=int(id_materie)
        materie = self.__repo_materii.cauta_materie(id_materie_modificat)
        if materie.getName().strip().lower() != nume.strip().lower() or materie.getTeacher().strip().lower() != profesor.strip().lower():
            raise EroareValidare(
                f"Materia cu id {id_materie} nu corespunde cu numele '{nume}' și profesorul '{profesor}'."
            )
        if nume_nou.strip()=="":
            raise EroareValidare("Numele materiei nu poate fi gol!")
        self.__repo_materii.modifica_nume_materie(materie,nume_nou)

    def modifica_nume_profesor(self,id_materie,nume,profesor,nume_nou):
        id_materie_modificat=int(id_materie)
        materie = self.__repo_materii.cauta_materie(id_materie_modificat)

        if materie.getName().strip().lower() != nume.strip().lower() or materie.getTeacher().strip().lower() != profesor.strip().lower():
            raise EroareValidare(
                f"Materia cu id {id_materie} nu corespunde cu numele '{nume}' și profesorul '{profesor}'."
            )
        self.__repo_materii.modifica_nume_profesor(materie,nume_nou)

    def cauta_materie(self,id_materie):
        id_materie_nou=int(id_materie)
        return self.__repo_materii.cauta_materie(self,id_materie_nou)

    def get_all_materii(self):
        return self.__repo_materii.get_all_materii()



