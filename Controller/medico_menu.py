from Repository.consulta_repositorio import ConsultaRepositorio
from Repository.horario_repositorio import HorarioRepositorio
from Repository.usuario_repositorio import UsuarioRepositorio
from Model.prontuario import Prontuario
from Repository.prontuario_repositorio import ProntuarioRepositorio
from utils.datetime_utils import mysql_to_br
from Controller.internacao_menu import menu_internacao
from Repository.auditoria import Auditoria


def menu_medico(usuario, unidade):

    while True:
        print(f"\n=== Menu Médico ({usuario.nome}) ===")
        print("Unidade atual:", unidade["nome"])
        print("---------------------------------------")
        print("1 - Ver consultas agendadas")
        print("2 - Atender consulta")
        print("3 - Gerenciar horários disponíveis")
        print("4 - Ver histórico de um paciente")
        print("5 - Cancelar consulta")
        print("6 - Gestão de Internação e UTI")
        print("7 - Logout")

        escolha = input("Escolha: ").strip()

        if escolha == "1":
            consultas = ConsultaRepositorio.listar_por_medico(usuario.id)

            if not consultas:
                print("Nenhuma consulta agendada.")
                continue

            print("\n=== Consultas Agendadas ===")
            for c in consultas:
                print(
                    f"ID:{c['id']} | Paciente:{c['paciente_id']} | "
                    f"Data:{mysql_to_br(c['data_hora'])} | Status:{c['status']}"
                )

        elif escolha == "2":
            cid = int(input("ID da consulta para atender: ").strip())
            consulta = ConsultaRepositorio.get_by_id(cid)

            if not consulta:
                print("Consulta não encontrada.")
                continue

            if consulta["medico_id"] != usuario.id:
                print("Você não pode atender esta consulta.")
                continue

            paciente_id = consulta["paciente_id"]

            print("\n=== Atendimento ===")
            anotacoes = input("Anotações: ").strip()
            prescricao = input("Prescrição: ").strip()

            pront = Prontuario(
                id=None,
                consulta_id=cid,
                paciente_id=paciente_id,
                profissional_id=usuario.id,
                anotacoes=anotacoes,
                prescricao=prescricao
            )

            pid = ProntuarioRepositorio.criar_prontuario(pront)
            ConsultaRepositorio.marcar_concluida(cid)

            Auditoria.log(usuario.id, "atender_consulta", f"consulta_id={cid}", unidade["id"])

            print(f"Consulta concluída! Prontuário ID: {pid}")

        elif escolha == "3":
            print("\n=== Seus Horários ===")
            horarios = HorarioRepositorio.listar_por_profissional(usuario.id)
            for h in horarios:
                print(f"ID:{h['id']} | {mysql_to_br(h['data_hora'])}")

        elif escolha == "4":
            termo = input("Nome ou CPF do paciente: ").strip()
            resultados = UsuarioRepositorio.buscar_paciente(termo)

            if not resultados:
                print("Nenhum paciente encontrado.")
                continue

            print("\n=== Pacientes Encontrados ===")
            for p in resultados:
                print(f"ID:{p['id']} | {p['nome']} | CPF:{p['cpf']}")

            pid = int(input("Escolha o ID: ").strip())
            historico = ProntuarioRepositorio.historico_do_paciente(pid)

            if not historico:
                print("Nenhum prontuário encontrado.")
                continue

            print("\n=== Histórico Clínico ===")
            for h in historico:
                print(
                    f"Consulta {h['consulta_id']} - {mysql_to_br(h['criado_em'])}\n"
                    f"Profissional: {h['profissional_nome']}\n"
                    f"Anotações: {h['anotacoes']}\n"
                    f"Prescrição: {h['prescricao']}\n"
                    "----------------------------------"
                )
        elif escolha == "5":
            consultas = ConsultaRepositorio.listar_por_medico(usuario.id)

            if not consultas:
                print("Nenhuma consulta agendada.")
                continue

            print("\n=== Consultas do Médico ===")
            for c in consultas:
                print(
                    f"ID:{c['id']} | Paciente:{c['paciente_id']} | "
                    f"Data:{mysql_to_br(c['data_hora'])} | Status:{c['status']}"
                )

            cid = int(input("ID da consulta para cancelar: ").strip())
            resultado = ConsultaRepositorio.cancelar_consulta(cid, usuario.id, "medico")

            if resultado == "ok":
                Auditoria.log(usuario.id, "cancelar_consulta", f"id={cid}", unidade["id"])
                print("Consulta cancelada com sucesso!")
            elif resultado == "nao_existe":
                print("Consulta não encontrada.")
            elif resultado == "negado":
                print("Esta consulta não pertence ao médico.")
            elif resultado == "nao_permite":
                print("Somente consultas agendadas podem ser canceladas.")
            else:
                print("Erro ao cancelar consulta.")

        elif escolha == "6":
            if (usuario.especialidade or "").lower() == "uti":
                Auditoria.log(usuario.id, "abrir_gestao_uti_medico", "", unidade["id"])
                menu_internacao(usuario, unidade)
            else:
                print("Apenas médicos de UTI podem acessar este módulo.")

        elif escolha == "7":
            Auditoria.log(usuario.id, "logout_medico", "", unidade["id"])
            print("Logout realizado com sucesso.")
            break

        else:
            print("Opção inválida.")
