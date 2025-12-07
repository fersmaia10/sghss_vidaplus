from Repository.usuario_repositorio import UsuarioRepositorio
from Repository.leito_repositorio import LeitoRepositorio
from Repository.internacao_repositorio import InternacaoRepositorio
from Repository.auditoria import Auditoria


def menu_internacao(usuario, unidade):

    while True:
        print(f"\n=== Gestão de Internação e UTI ({usuario.nome}) ===")
        print("1 - Internar paciente em um leito")
        print("2 - Transferir paciente")
        print("3 - Dar alta (somente médicos)")
        print("4 - Listar pacientes internados")
        print("5 - Registrar evolução multiprofissional")
        print("6 - Ver evoluções de um internado")
        print("7 - Voltar")

        opc = input("Escolha: ").strip()

        if opc == "1":
            print("\n=== Buscar Paciente ===")
            termo = input("Digite nome ou CPF do paciente: ").strip()
            pacientes = UsuarioRepositorio.buscar_paciente(termo)

            if not pacientes:
                print("Nenhum paciente encontrado.")
                continue

            print("\n=== Pacientes Encontrados ===")
            for p in pacientes:
                print(f"ID:{p['id']} | Nome:{p['nome']} | CPF:{p['cpf']} | Email:{p['email']}")

            paciente_id = int(input("\nDigite o ID do paciente desejado: ").strip())

            if InternacaoRepositorio.ja_esta_internado(paciente_id):
                print("O paciente já possui internação ativa. Não é possível internar novamente.")
                continue

            leitos = LeitoRepositorio.listar_livres_unidade(unidade["id"])

            if not leitos:
                print("Nenhum leito livre disponível na unidade.")
                continue

            print("\n=== Leitos Disponíveis ===")
            for l in leitos:
                print(f"ID:{l['id']} | Ala:{l['ala_nome']} | Número:{l['numero']}")

            leito_id = int(input("Digite o ID do leito escolhido: ").strip())

            ok = LeitoRepositorio.ocupar_leito(leito_id, paciente_id)
            if not ok:
                print("Não foi possível ocupar o leito.")
                continue

            inter_id = InternacaoRepositorio.internar(paciente_id, leito_id, usuario.id)
            print(f"Paciente internado com sucesso. Internação ID: {inter_id}")

        elif opc == "2":
            internados = InternacaoRepositorio.listar_pacientes_unidade(unidade["id"])

            if not internados:
                print("Nenhum paciente internado nesta unidade.")
                continue

            print("\n=== Pacientes Internados ===")
            for i in internados:
                print(f"Internação:{i['internacao_id']} | Paciente:{i['paciente_nome']} | Leito:{i['leito_numero']}")

            inter_id = int(input("\nID da internação para transferir: ").strip())

            leitos = LeitoRepositorio.listar_livres_unidade(unidade["id"])

            if not leitos:
                print("Nenhum leito livre disponível.")
                continue

            print("\n=== Leitos Disponíveis ===")
            for l in leitos:
                print(f"ID:{l['id']} | Ala:{l['ala_nome']} | Número:{l['numero']}")

            novo_leito = int(input("ID do novo leito: ").strip())

            ok = InternacaoRepositorio.transferir(intr_id=inter_id, novo_leito_id=novo_leito)

            if ok:
                print("Transferência realizada com sucesso.")
            else:
                print("Não foi possível transferir o paciente.")

        elif opc == "3":
            if (usuario.especialidade or "").lower() != "uti":
                print("Somente médicos de UTI podem dar alta.")
                continue

            internados = InternacaoRepositorio.listar_pacientes_unidade(unidade["id"])

            if not internados:
                print("Nenhum paciente internado nesta unidade.")
                continue

            print("\n=== Pacientes Internados ===")
            for i in internados:
                print(f"Internação:{i['internacao_id']} | Paciente:{i['paciente_nome']} | Leito:{i['leito_numero']}")

            inter_id = int(input("\nID da internação para alta: ").strip())

            ok = InternacaoRepositorio.registrar_alta(inter_id)

            if ok:
                print("Alta registrada com sucesso.")
            else:
                print("Não foi possível registrar a alta.")

        elif opc == "4":
            internados = InternacaoRepositorio.listar_pacientes_unidade(unidade["id"])

            if not internados:
                print("Nenhum paciente internado nesta unidade.")
                continue

            print("\n=== Pacientes Internados ===")
            for i in internados:
                print(f"Internação:{i['internacao_id']} | Paciente:{i['paciente_nome']} | Ala:{i['ala_nome']} | Leito:{i['leito_numero']}")

        elif opc == "5":
            internados = InternacaoRepositorio.listar_pacientes_unidade(unidade["id"])

            if not internados:
                print("Nenhum paciente internado nesta unidade.")
                continue

            print("\n=== Pacientes Internados ===")
            for i in internados:
                print(f"Internação:{i['internacao_id']} | Paciente:{i['paciente_nome']} | Leito:{i['leito_numero']}")

            inter_id = int(input("\nID da internação: ").strip())
            texto = input("Descreva a evolução: ").strip()

            ok = InternacaoRepositorio.registrar_evolucao(inter_id, usuario.id, texto)

            if ok:
                print("Evolução registrada.")
            else:
                print("Não foi possível registrar a evolução.")

        elif opc == "6":
            internados = InternacaoRepositorio.listar_pacientes_unidade(unidade["id"])

            if not internados:
                print("Nenhum paciente internado.")
                continue

            print("\n=== Pacientes Internados ===")
            for i in internados:
                print(f"Internação:{i['internacao_id']} | Paciente:{i['paciente_nome']} | Leito:{i['leito_numero']}")

            inter_id = int(input("\nID da internação: ").strip())

            evolucoes = InternacaoRepositorio.listar_evolucoes(inter_id)

            if not evolucoes:
                print("Nenhuma evolução registrada.")
                continue

            print("\n=== Evoluções ===")
            for e in evolucoes:
                print(f"{e['criado_em']} | Profissional:{e['profissional_nome']} | Evolução:{e['texto']}")

        elif opc == "7":
            break

        else:
            print("Opção inválida.")