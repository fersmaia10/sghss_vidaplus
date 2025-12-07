from database.connection import conectar

class UnidadeRepositorio:

    @staticmethod
    def listar():
        conexao = conectar()
        cursor = conexao.cursor(dictionary=True)
        cursor.execute("SELECT * FROM unidades ORDER BY nome")
        resultado = cursor.fetchall()
        cursor.close()
        conexao.close()
        return resultado

    @staticmethod
    def buscar_id(uid):
        conexao = conectar()
        cursor = conexao.cursor(dictionary=True)
        cursor.execute("SELECT * FROM unidades WHERE id = %s", (uid,))
        resultado = cursor.fetchone()
        cursor.close()
        conexao.close()
        return resultado
