from Repository.usuario_repositorio import UsuarioRepositorio
from Repository.horario_repositorio import HorarioRepositorio
from Repository.consulta_repositorio import ConsultaRepositorio
from Repository.prontuario_repositorio import ProntuarioRepositorio
from Repository.auditoria import Auditoria
from utils.datetime_utils import mysql_to_br


def menu_paciente(usuario, unidade):

    while True:
        print(f"\n=== Menu Paciente ({usuario.nome}) ===")
        print("1 - Agendar consulta")
        print("2 - Ver consultas agendadas")
        print("3 - Ver prontuários")
        print("4 - Ver histórico de consultas")
        print("5 - Cancelar consulta")
        print("6 - Logout")
        opc = input("Escolha: ").strip()

        if opc == "1":

            print("\n=== Buscar médico ===")
            print("1 - Buscar por especialidade")
            print("2 - Listar todos os médicos")
            print("3 - Voltar")

            tipo = input("Escolha: ").strip()

            if tipo == "3":
                continue

            if tipo == "1":
                termo = input("Digite a especialidade (ex: cardio, fono, dermato): ").strip()
                medicos = UsuarioRepositorio.buscar_medicos_por_especialidade(unidade["id"], termo)

                if not medicos:
                    print("Nenhum médico encontrado para essa especialidade.")
                    continue

                print("\n=== Médicos encontrados ===")
                for m in medicos:
                    print(f"ID:{m['id']} Nome:{m['nome']} Especialidade:{m['especialidade']}")

            elif tipo == "2":
                medicos = UsuarioRepositorio.listar_medicos_unidade(unidade["id"])
                if not medicos:
                    print("Nenhum médico cadastrado nesta unidade.")
                    continue

                print("\n=== Médicos disponíveis ===")
                for m in medicos:
                    print(f"ID:{m['id']} Nome:{m['nome']} Especialidade:{m['especialidade']}")

            else:
                print("Opção inválida.")
                continue

            medico_id = int(input("\nID do médico desejado: ").strip())
            horarios = HorarioRepositorio.listar_disponiveis(medico_id)

            if not horarios:
                print("Nenhum horário disponível para este médico.")
                continue

            print("\n=== Horários Disponíveis ===")
            for h in horarios:
                print(f"ID:{h['id']} Data: {mysql_to_br(h['data_hora'])}")

            slot_id = int(input("Escolha o ID do horário: ").strip())

            cid = ConsultaRepositorio.agendar(usuario.id, medico_id, slot_id)

            print(f"\nConsulta agendada com sucesso! ID: {cid}")
            Auditoria.log(usuario.id, "agendar_consulta", f"consulta={cid}, medico={medico_id}, slot={slot_id}")

        elif opc == "2":
            consultas = ConsultaRepositorio.listar_por_paciente(usuario.id)

            if not consultas:
                print("Nenhuma consulta agendada.")
                continue

            print("\n=== Minhas Consultas ===")
            for c in consultas:
                print(f"ID:{c['id']} Médico:{c['medico_nome']} Data:{mysql_to_br(c['data_hora'])} Status:{c['status']}")

        elif opc == "3":
            prontuarios = ProntuarioRepositorio.listar_por_paciente(usuario.id)

            if not prontuarios:
                print("Nenhum prontuário encontrado.")
                continue

            print("\n=== Prontuários ===")
            for p in prontuarios:
                print("\n--------------------------------")
                print(f"Consulta ID: {p.get('consulta_id')}")
                prof = p.get("profissional_nome") or p.get("profissional_id") or "Desconhecido"
                print(f"Profissional: {prof}")
                if p.get("criado_em"):
                    print(f"Data: {mysql_to_br(p['criado_em'])}")
                print(f"Anotações: {p.get('anotacoes')}")
                print(f"Prescrição: {p.get('prescricao')}")

        elif opc == "4":
            historico = ConsultaRepositorio.listar_historico_por_paciente(usuario.id)

            if not historico:
                print("Nenhum histórico encontrado.")
                continue

            print("\n=== Histórico de Consultas ===")
            for c in historico:
                print(f"ID:{c['id']} | Médico:{c['medico_nome']} | Data:{mysql_to_br(c['data_hora'])} | Status:{c['status']}")

        elif opc == "5":
            consultas = ConsultaRepositorio.listar_por_paciente(usuario.id)

            if not consultas:
                print("Nenhuma consulta encontrada.")
                continue

            print("\n=== Minhas Consultas ===")
            for c in consultas:
                print(f"ID:{c['id']} Médico:{c['medico_nome']} Data:{mysql_to_br(c['data_hora'])} Status:{c['status']}")

            cid = int(input("ID da consulta para cancelar: ").strip())

            resultado = ConsultaRepositorio.cancelar_consulta(cid, usuario.id, "paciente")

            if resultado == "ok":
                print("Consulta cancelada com sucesso!")
            elif resultado == "nao_existe":
                print("Consulta não encontrada.")
            elif resultado == "negado":
                print("Você não pode cancelar esta consulta.")
            elif resultado == "nao_permite":
                print("Somente consultas AGENDADAS podem ser canceladas.")
            else:
                print("Erro ao cancelar consulta.")

                
        elif opc == "6":
            print("Logout realizado com sucesso.")
            Auditoria.log(usuario.id, "logout", "Paciente saiu do sistema")
            break

        else:
            print("Opção inválida.")
