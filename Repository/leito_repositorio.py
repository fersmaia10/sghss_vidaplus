from database.connection import conectar

class LeitoRepositorio:
    @staticmethod
    def criar_leitos_automatico(ala_id, total):
        conexao = conectar()
        cursor = conexao.cursor()
        try:
            cursor.execute("SELECT COALESCE(MAX(numero), 0) FROM leitos WHERE ala_id = %s", (ala_id,))
            max_numero = cursor.fetchone()[0]

            start = int(max_numero) + 1

            for numero in range(start, start + int(total)):
                cursor.execute("""
                    INSERT INTO leitos (ala_id, numero, ocupado)
                    VALUES (%s, %s, 0)
                """, (ala_id, numero))

            conexao.commit()
            return True

        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def listar_por_ala(ala_id):
        conexao = conectar()
        cursor = conexao.cursor(dictionary=True)
        try:
            cursor.execute("""
                SELECT id, ala_id, numero, ocupado, paciente_id
                FROM leitos
                WHERE ala_id = %s
                ORDER BY numero
            """, (ala_id,))
            return cursor.fetchall()
        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def leitos_livres_por_ala(ala_id):
        conexao = conectar()
        cursor = conexao.cursor(dictionary=True)
        try:
            cursor.execute("""
                SELECT id, numero
                FROM leitos
                WHERE ala_id = %s AND ocupado = 0
                ORDER BY numero
            """, (ala_id,))
            return cursor.fetchall()
        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def listar_livres_unidade(unidade_id):
        """
        Retorna todos os leitos livres da unidade, independentemente da ala.
        """
        conexao = conectar()
        cursor = conexao.cursor(dictionary=True)
        try:
            cursor.execute("""
                SELECT l.id, l.numero, l.ocupado,
                       a.nome AS ala_nome, a.id AS ala_id
                FROM leitos l
                JOIN alas a ON a.id = l.ala_id
                WHERE a.unidade_id = %s
                  AND l.ocupado = 0
                ORDER BY a.nome, l.numero
            """, (unidade_id,))
            
            return cursor.fetchall()
        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def ocupar_leito(leito_id, paciente_id):
        conexao = conectar()
        cursor = conexao.cursor()
        try:
            cursor.execute("""
                UPDATE leitos
                SET ocupado = 1, paciente_id = %s
                WHERE id = %s AND ocupado = 0
            """, (paciente_id, leito_id))

            conexao.commit()
            return cursor.rowcount > 0
        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def liberar_leito(leito_id):
        conexao = conectar()
        cursor = conexao.cursor()
        try:
            cursor.execute("""
                UPDATE leitos
                SET ocupado = 0, paciente_id = NULL
                WHERE id = %s
            """, (leito_id,))

            conexao.commit()
            return cursor.rowcount > 0
        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def remover_leito(leito_id):
        conexao = conectar()
        cursor = conexao.cursor(dictionary=True)
        try:
            cursor.execute("SELECT id, ocupado FROM leitos WHERE id = %s", (leito_id,))
            leito = cursor.fetchone()

            if not leito:
                return "nao_existe"   # Leito não encontrado

            if leito["ocupado"] == 1:
                return "ocupado"

            cursor.execute("""
                SELECT COUNT(*) AS total
                FROM internacoes
                WHERE leito_id = %s
            """, (leito_id,))
            historico = cursor.fetchone()["total"]

            if historico > 0:
                return "historico"

            cursor.execute("DELETE FROM leitos WHERE id = %s", (leito_id,))
            conexao.commit()

            return "removido"

        finally:
            cursor.close()
            conexao.close()
