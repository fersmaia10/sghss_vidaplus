from database.connection import conectar

class AlaRepositorio:

    @staticmethod
    def criar_ala(unidade_id, nome, descricao, total_leitos):
        conexao = conectar()
        cursor = conexao.cursor()

        cursor.execute("""
            INSERT INTO alas (unidade_id, nome, descricao, total_leitos)
            VALUES (%s, %s, %s, %s)
        """, (unidade_id, nome, descricao, total_leitos))

        conexao.commit()
        ala_id = cursor.lastrowid
        cursor.close()
        conexao.close()
        return ala_id


    @staticmethod
    def listar_alas(unidade_id):
        conexao = conectar()
        cursor = conexao.cursor(dictionary=True)

        cursor.execute("""
            SELECT id, nome, descricao, total_leitos
            FROM alas
            WHERE unidade_id = %s
            ORDER BY nome
        """, (unidade_id,))

        alas = cursor.fetchall()
        cursor.close()
        conexao.close()
        return alas


    @staticmethod
    def editar_ala(ala_id, novo_nome, nova_desc):
        conexao = conectar()
        cursor = conexao.cursor()

        cursor.execute("""
            UPDATE alas
            SET nome = %s, descricao = %s
            WHERE id = %s
        """, (novo_nome, nova_desc, ala_id))

        conexao.commit()
        cursor.close()
        conexao.close()
        return True


    @staticmethod
    def remover_ala(ala_id):
        conexao = conectar()
        cursor = conexao.cursor()

        cursor.execute("SELECT COUNT(*) FROM leitos WHERE ala_id = %s", (ala_id,))
        qtd_leitos = cursor.fetchone()[0]

        if qtd_leitos > 0:
            cursor.close()
            conexao.close()
            return False

        cursor.execute("DELETE FROM alas WHERE id = %s", (ala_id,))
        conexao.commit()

        ok = cursor.rowcount > 0
        cursor.close()
        conexao.close()
        return ok
