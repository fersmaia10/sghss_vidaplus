from database.connection import conectar
from Model.exames import Exame
import logging

logger = logging.getLogger("sghss.exame_repo")
logger.setLevel(logging.INFO)
logger.addHandler(logging.FileHandler("sghss_exame_repo.log"))

class ExameRepositorio:

    @staticmethod
    def create_exame(e: Exame) -> int:
        conexao = conectar()
        try:
            cursor = conexao.cursor()
            sql = """INSERT INTO exames (paciente_id, tipo, resultado, data_exame)
                     VALUES (%s,%s,%s,%s)"""
            cursor.execute(sql, (e.paciente_id, e.tipo, e.resultado, e.data_exame))
            conexao.commit()
            return cursor.lastrowid
        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def list_by_paciente(paciente_id: int):
        conexao = conectar()
        try:
            cursor = conexao.cursor(dictionary=True)
            cursor.execute("SELECT * FROM exames WHERE paciente_id = %s ORDER BY data_exame DESC", (paciente_id,))
            return cursor.fetchall()
        finally:
            cursor.close()
            conexao.close()
