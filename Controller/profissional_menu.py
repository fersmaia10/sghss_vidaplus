from Controller.internacao_menu import menu_internacao
from Repository.auditoria import Auditoria


def menu_profissional(usuario, unidade):

    while True:
        print(f"\n=== Menu Profissional ({usuario.nome}) ===")
        print("2 - Gestão de Internação e UTI")
        print("3 - Logout")

        opc = input("Escolha: ").strip()

        if opc == "2":
            Auditoria.log(usuario.id, "abrir_gestao_profissional", "", unidade["id"])
            menu_internacao(usuario, unidade)

        elif opc == "3":
            Auditoria.log(usuario.id, "logout_profissional", "", unidade["id"])
            break

        else:
            print("Opção inválida.")