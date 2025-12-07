from Repository.usuario_repositorio import UsuarioRepositorio
from Repository.auditoria import Auditoria
from Repository.ala_repositorio import AlaRepositorio
from Repository.leito_repositorio import LeitoRepositorio
from Repository.auditoria import Auditoria
from utils.export_csv import exportar_auditoria_csv
from utils.export_pdf import exportar_auditoria_pdf
from Model.usuario import Usuario
from database.connection import conectar


def cadastrar_paciente_fluxo(unidade):
    print("\n=== Cadastro de Paciente ===")
    print("Unidade atual:", unidade["nome"])

    termo = input("Digite CPF ou Nome do paciente: ").strip()
    resultados = UsuarioRepositorio.buscar_paciente(termo)

    if resultados:
        print("\n=== Pacientes encontrados ===")
        for p in resultados:
            print(f"ID:{p['id']} Nome:{p['nome']} CPF:{p['cpf']} Email:{p['email']}")

        escolha = input("\nO paciente está na lista? (s/n): ").strip().lower()

        if escolha == "s":
            pid = int(input("Digite o ID do paciente desejado: ").strip())
            print(f"Paciente selecionado! ID={pid}")
            return pid

    print("\nNenhum paciente encontrado. Vamos cadastrar um novo.")

    nome = input("Nome completo: ").strip()
    cpf = input("CPF: ").strip()
    email = input("Email: ").strip()
    telefone = input("Telefone: ").strip()
    senha = input("Senha: ").strip()

    hashed = UsuarioRepositorio.hash_password(senha)

    novo = Usuario(
        id=None,
        nome=nome,
        cpf=cpf,
        email=email,
        senha=hashed,
        telefone=telefone,
        perfil="paciente",
        unidade_id=unidade["id"]
    )

    uid = UsuarioRepositorio.criar_usuario(novo)
    print(f"Paciente cadastrado com sucesso! ID: {uid}")
    return uid


def cadastrar_usuario(perfil, unidade):
    print(f"\n=== Cadastro de {perfil.capitalize()} ===")
    print("Unidade atual:", unidade["nome"])

    nome = input("Nome: ").strip()
    cpf = input("CPF: ").strip()
    email = input("Email: ").strip()
    telefone = input("Telefone: ").strip()
    senha = input("Senha: ").strip()

    conselho = None
    especialidade = None

    if perfil in ("medico", "profissional"):
        conselho = input("Conselho (CRM/COREN/ID) (opcional): ").strip()
        especialidade = input("Especialidade (opcional): ").strip()

    hashed = UsuarioRepositorio.hash_password(senha)

    novo = Usuario(
        id=None,
        nome=nome,
        cpf=cpf,
        email=email,
        senha=hashed,
        telefone=telefone,
        perfil=perfil,
        conselho=conselho if conselho else None,
        especialidade=especialidade if especialidade else None,
        unidade_id=unidade["id"]
    )

    uid = UsuarioRepositorio.criar_usuario(novo)
    print(f"{perfil.capitalize()} cadastrado com sucesso! ID: {uid}")
    return uid


def listar_usuarios():
    conexao = conectar()
    cursor = conexao.cursor(dictionary=True)

    cursor.execute("SELECT id, nome, email, perfil, unidade_id FROM usuarios ORDER BY criado_em DESC")
    resultado = cursor.fetchall()

    for r in resultado:
        print(f"ID:{r['id']} Nome:{r['nome']} Email:{r['email']} Perfil:{r['perfil']} Unidade:{r['unidade_id']}")

    cursor.close()
    conexao.close()


def alterar_unidade_usuario():
    print("\n=== Alterar Unidade de Usuário ===")
    user_id = int(input("ID do usuário: ").strip())
    nova_unidade = int(input("Nova unidade (ID): ").strip())

    ok = UsuarioRepositorio.definir_unidade(user_id, nova_unidade)

    if ok:
        print("Unidade atualizada com sucesso.")
    else:
        print("Falha ao atualizar unidade.")


def menu_gerenciar_alas_e_leitos(unidade):
    while True:
        print("\n=== Gerenciamento de Alas e Leitos ===")
        print("1 - Criar ala")
        print("2 - Editar ala")
        print("3 - Remover ala")
        print("4 - Adicionar leito a uma ala")
        print("5 - Remover leito de uma ala")
        print("6 - Listar alas e leitos")
        print("7 - Voltar")

        opc = input("Escolha: ").strip()

        if opc == "1":
            nome = input("Nome da ala: ").strip()
            descricao = input("Descricao: ").strip()
            total = int(input("Quantidade de leitos iniciais: ").strip())

            ala_id = AlaRepositorio.criar_ala(unidade["id"], nome, descricao, total)
            LeitoRepositorio.criar_leitos_automatico(ala_id, total)
            print("Ala criada com sucesso.")

        elif opc == "2":
            alas = AlaRepositorio.listar_alas(unidade["id"])
            for a in alas:
                print(f"ID:{a['id']} Nome:{a['nome']}")

            ala_id = int(input("ID da ala para editar: ").strip())
            novo_nome = input("Novo nome: ").strip()
            nova_desc = input("Nova descricao: ").strip()
            AlaRepositorio.editar_ala(ala_id, novo_nome, nova_desc)
            print("Ala editada com sucesso.")

        elif opc == "3":
            alas = AlaRepositorio.listar_alas(unidade["id"])
            for a in alas:
                print(f"ID:{a['id']} Nome:{a['nome']}")

            ala_id = int(input("ID da ala para remover: ").strip())
            ok = AlaRepositorio.remover_ala(ala_id)

            if ok:
                print("Ala removida com sucesso.")
            else:
                print("Nao foi possivel remover a ala.")

        elif opc == "4":
            alas = AlaRepositorio.listar_alas(unidade["id"])
            for a in alas:
                print(f"ID:{a['id']} Nome:{a['nome']}")

            ala_id = int(input("ID da ala: ").strip())
            qtd = int(input("Quantidade de leitos a adicionar: ").strip())
            LeitoRepositorio.criar_leitos_automatico(ala_id, qtd)
            print("Leitos adicionados.")

        elif opc == "5":
            alas = AlaRepositorio.listar_alas(unidade["id"])
            for a in alas:
                print(f"ID:{a['id']} Nome:{a['nome']}")

            ala_id = int(input("ID da ala: ").strip())
            leitos = LeitoRepositorio.listar_por_ala(ala_id)

            for l in leitos:
                status = "Livre" if l["ocupado"] == 0 else "Ocupado"
                print(f"Leito ID:{l['id']} Numero:{l['numero']} {status}")

            leito_id = int(input("ID do leito para remover: ").strip())
            resultado = LeitoRepositorio.remover_leito(leito_id)

            if resultado == "removido":
                print("Leito removido com sucesso.")
            elif resultado == "ocupado":
                print("Nao e possivel remover um leito ocupado.")
            elif resultado == "historico":
                print("Este leito possui internacoes registradas. Remocao bloqueada.")
            elif resultado == "nao_existe":
                print("Leito nao encontrado.")
            else:
                print("Erro ao remover leito.")

        elif opc == "6":
            alas = AlaRepositorio.listar_alas(unidade["id"])
            for a in alas:
                print(f"\nAla {a['nome']} ID:{a['id']}")
                leitos = LeitoRepositorio.listar_por_ala(a["id"])
                for l in leitos:
                    status = "Livre" if l["ocupado"] == 0 else "Ocupado"
                    print(f"Leito {l['numero']} ID:{l['id']} {status}")

        elif opc == "7":
            break

        else:
            print("Opcao invalida.")

def listar_auditoria():
    print("\n=== Auditoria ===")
    print("1 - Visualizar na tela")
    print("2 - Baixar como CSV")
    print("3 - Baixar como PDF")
    print("4 - Voltar")
    
    opc = input("Escolha: ").strip()

    conexao = conectar()
    cursor = conexao.cursor(dictionary=True)

    cursor.execute("""
        SELECT 
            a.id,
            a.acao,
            a.detalhes,
            a.criado_em,
            u.nome AS usuario
        FROM auditoria a
        LEFT JOIN usuarios u ON u.id = a.usuario_id
        ORDER BY a.criado_em DESC
    """)

    registros = cursor.fetchall()
    cursor.close()
    conexao.close()

    if opc == "1":
        if not registros:
            print("Nenhum registro encontrado.")
            return
        
        for r in registros:
            print("----------------------------")
            print(f"ID: {r['id']}")
            print(f"Usuário: {r['usuario']}")
            print(f"Ação: {r['acao']}")
            print(f"Detalhes: {r['detalhes']}")
            print(f"Data: {r['criado_em']}")
        return

    elif opc == "2":
        caminho = exportar_auditoria_csv(registros)
        print(f"Arquivo CSV gerado em: {caminho}")

    elif opc == "3":
        caminho = exportar_auditoria_pdf(registros)
        print(f"Arquivo PDF gerado em: {caminho}")

    else:
        print("Voltando...")


def menu_admin(usuario, unidade):
    while True:
        print(f"\n=== Menu Administrador ({usuario.nome}) ===")
        print("Unidade atual:", unidade["nome"])
        print("---------------------------------------------")
        print("1 - Cadastrar Paciente")
        print("2 - Cadastrar Médico")
        print("3 - Cadastrar Profissional")
        print("4 - Listar Usuários")
        print("5 - Gerenciar Alas e Leitos")
        print("6 - Alterar unidade de usuário")
        print("7 - Ver Auditoria")
        print("8 - Logout")

        escolha = input("Escolha: ").strip()

        if escolha == "1":
            pid = cadastrar_paciente_fluxo(unidade)
            Auditoria.log(usuario.id, "cadastrar_paciente", f"id={pid}")

        elif escolha == "2":
            uid = cadastrar_usuario("medico", unidade)
            Auditoria.log(usuario.id, "cadastrar_medico", f"id={uid}", unidade["id"])


        elif escolha == "3":
            uid = cadastrar_usuario("profissional", unidade)
            Auditoria.log(usuario.id, "cadastrar_profissional", f"id={uid}", unidade["id"])

        elif escolha == "4":
            listar_usuarios()

        elif escolha == "5":
            Auditoria.log(usuario.id, "abrir_gerenciar_alas_leitos", "", unidade["id"])
            menu_gerenciar_alas_e_leitos(unidade)


        elif escolha == "6":
            alterar_unidade_usuario()
            Auditoria.log(usuario.id, "alterar_unidade_usuario", "", unidade["id"])


        elif escolha == "7":
            Auditoria.log(usuario.id, "visualizar_auditoria", "", unidade["id"])
            listar_auditoria()


        elif escolha == "8":
            Auditoria.log(usuario.id, "logout", "Admin fez logout")
            break

        else:
            print("Opcao invalida.")