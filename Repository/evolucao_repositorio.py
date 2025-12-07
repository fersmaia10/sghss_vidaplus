from database.connection import conectar

class EvolucaoRepositorio:

    @staticmethod
    def registrar_evolucao(internacao_id, profissional_id, anotacao):
        conexao = conectar()
        cursor = conexao.cursor()
        try:
            cursor.execute("""
                INSERT INTO evolucoes (internacao_id, profissional_id, anotacoes)
                VALUES (%s, %s, %s)
            """, (internacao_id, profissional_id, anotacao))
            conexao.commit()
            return cursor.lastrowid
        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def listar_por_internacao(internacao_id):
        conexao = conectar()
        cursor = conexao.cursor(dictionary=True)
        try:
            cursor.execute("""
                SELECT e.id, e.anotacoes, e.criado_em, u.nome AS profissional
                FROM evolucoes e
                JOIN usuarios u ON u.id = e.profissional_id
                WHERE e.internacao_id = %s
                ORDER BY e.criado_em DESC
            """, (internacao_id,))
            return cursor.fetchall()
        finally:
            cursor.close()
            conexao.close()
