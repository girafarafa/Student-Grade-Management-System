#MAIN
from Infrastructura.repo_note import RepoNote
from Infrastructura.repo_studenti import Repository
from Infrastructura.repo_materii import RepoMaterii
from Service.service import Service
from Service.service_materie import ServiceMaterii
from Service.service_note import SerivceNote
from UI.inferfata import Interfata
from Validation.validator_student import Validation
from Validation.validator_student import ValidatorMaterie
from Validation.validator_student import ValidatorNota

def main():



    repo_studenti=Repository("studenti.txt")
    validator_student=Validation()
    service_student=Service(repo_studenti,validator_student)

    #===Materii===
    repo_materii=RepoMaterii("materii.txt")
    validator_materie = ValidatorMaterie()
    service_materie=ServiceMaterii(repo_materii, validator_materie)

    #==Note==
    repo_note=RepoNote(repo_studenti,repo_materii,"note.txt")
    validator_note=ValidatorNota()
    service_note = SerivceNote(repo_note, repo_studenti, repo_materii, validator_note)

    ui = Interfata(service_student,service_materie,service_note)
    ui.run()

if __name__ == "__main__":
    main()