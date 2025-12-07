from database.connection import conectar
from utils.datetime_utils import mysql_to_br

class HorarioRepositorio:

    @staticmethod
    def criar_horario(medico_id, data_hora_mysql):
        conexao = conectar()
        cursor = conexao.cursor()
        try:
            # Verifica se já existe horário igual
            cursor.execute("""
                SELECT COUNT(*) FROM horarios
                WHERE medico_id = %s AND data_hora = %s
            """, (medico_id, data_hora_mysql))
            
            if cursor.fetchone()[0] > 0:
                return None  # horário duplicado

            cursor.execute("""
                INSERT INTO horarios (medico_id, data_hora, status)
                VALUES (%s, %s, 'livre')
            """, (medico_id, data_hora_mysql))
            
            conexao.commit()
            return cursor.lastrowid

        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def listar_disponiveis(medico_id):
        """
        LISTA APENAS HORÁRIOS LIVRES PARA O PACIENTE AGENDAR
        """
        conexao = conectar()
        cursor = conexao.cursor(dictionary=True)
        try:
            cursor.execute("""
                SELECT id, data_hora
                FROM horarios
                WHERE medico_id = %s AND status = 'livre'
                ORDER BY data_hora
            """, (medico_id,))
            
            return cursor.fetchall()

        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def ocupar_horario(horario_id):
        """
        Quando o paciente agenda uma consulta, o horário deixa de ser 'livre'
        """
        conexao = conectar()
        cursor = conexao.cursor()
        try:
            cursor.execute("""
                UPDATE horarios
                SET status = 'ocupado'
                WHERE id = %s
            """, (horario_id,))
            conexao.commit()
            return cursor.rowcount > 0
        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def deletar_horario(horario_id):
        """
        Médico pode deletar um horário não ocupado
        """
        conexao = conectar()
        cursor = conexao.cursor()
        try:
            cursor.execute("""
                DELETE FROM horarios
                WHERE id = %s AND status = 'livre'
            """, (horario_id,))
            conexao.commit()
            return cursor.rowcount > 0
        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def listar_por_profissional(medico_id):
        """
        Lista TODOS os horários cadastrados por um médico,
        independente de estarem livres ou ocupados.
        """
        conexao = conectar()
        cursor = conexao.cursor(dictionary=True)
        try:
            cursor.execute("""
                SELECT id, data_hora, status
                FROM horarios
                WHERE medico_id = %s
                ORDER BY data_hora
            """, (medico_id,))
            return cursor.fetchall()
        finally:
            cursor.close()
            conexao.close()
