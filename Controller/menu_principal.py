from Repository.usuario_repositorio import UsuarioRepositorio
from Repository.unidade_repositorio import UnidadeRepositorio
from Controller.admin_menu import menu_admin
from Controller.medico_menu import menu_medico
from Controller.profissional_menu import menu_profissional
from Controller.paciente_menu import menu_paciente


def selecionar_unidade():
    unidades = UnidadeRepositorio.listar()

    if not unidades:
        print("⚠ Nenhuma unidade cadastrada!")
        return None

    print("\n=== Escolha a Unidade ===")
    for u in unidades:
        print(f"{u['id']} - {u['nome']} ({u['endereco']})")

    try:
        escolha = int(input("ID da unidade: ").strip())
        unidade = UnidadeRepositorio.buscar_id(escolha)
        return unidade
    except:
        print("Unidade inválida.")
        return None
    
def menu_principal():

    unidade = selecionar_unidade()
    if unidade is None:
        print("Nenhuma unidade selecionada. Encerrando...")
        return

    print(f"\nUnidade selecionada: {unidade['nome']}")

    while True:
        print("\n=== SGHSS VidaPlus ===")
        print("1 - Login Administrador")
        print("2 - Login Médico")
        print("3 - Login Profissional")
        print("4 - Login Paciente")
        print("5 - Trocar Unidade")
        print("6 - Sair")
        esc = input("Escolha: ").strip()

        if esc == "5":
            return menu_principal()

        if esc == "6":
            print("Saindo...")
            break

        email = input("Email: ").strip()
        senha = input("Senha: ").strip()

        usuario = UsuarioRepositorio.verify_password(email, senha)
        if not usuario:
            print("Credenciais inválidas!")
            continue

        if usuario.unidade_id != unidade["id"]:
            print("Este usuário não pertence a esta unidade!")
            continue

        if usuario.perfil == "admin" and esc == "1":
            menu_admin(usuario, unidade)
        elif usuario.perfil == "medico" and esc == "2":
            menu_medico(usuario, unidade)
        elif usuario.perfil == "profissional" and esc == "3":
            menu_profissional(usuario, unidade)
        elif usuario.perfil == "paciente" and esc == "4":
            menu_paciente(usuario, unidade)
        else:
            print("Perfil não corresponde ao tipo de login selecionado.")
