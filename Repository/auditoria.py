from database.connection import conectar

class Auditoria:

    @staticmethod
    def log(usuario_id, acao, detalhes="", unidade_id=None):
        conexao = conectar()
        cursor = conexao.cursor()

        try:
            cursor.execute("""
                INSERT INTO auditoria (usuario_id, acao, detalhes, unidade_id, criado_em)
                VALUES (%s, %s, %s, %s, NOW())
            """, (usuario_id, acao, detalhes, unidade_id))

            conexao.commit()

        finally:
            cursor.close()
            conexao.close()