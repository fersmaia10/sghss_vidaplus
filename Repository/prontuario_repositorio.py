from database.connection import conectar

class ProntuarioRepositorio:

    @staticmethod
    def criar_prontuario(prontuario):
        conn = conectar()
        cursor = conn.cursor()
        try:
            cursor.execute("""
                INSERT INTO prontuarios (consulta_id, paciente_id, profissional_id, anotacoes, prescricao)
                VALUES (%s, %s, %s, %s, %s)
            """, (prontuario.consulta_id, prontuario.paciente_id, prontuario.profissional_id, prontuario.anotacoes, prontuario.prescricao))
            conn.commit()
            return cursor.lastrowid
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def listar_por_paciente(paciente_id):
        conn = conectar()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("""
                SELECT
                    p.id,
                    p.consulta_id,
                    p.paciente_id,
                    p.profissional_id,
                    pr.nome AS profissional_nome,
                    p.anotacoes,
                    p.prescricao,
                    p.criado_em
                FROM prontuarios p
                JOIN usuarios pr ON pr.id = p.profissional_id
                WHERE p.paciente_id = %s
                ORDER BY p.criado_em DESC
            """, (paciente_id,))
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()
