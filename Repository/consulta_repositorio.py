from database.connection import conectar


class ConsultaRepositorio:

    @staticmethod
    def criar(medico_id, paciente_id, data_hora):
        conexao = conectar()
        cursor = conexao.cursor()

        try:
            cursor.execute("""
                INSERT INTO consultas (medico_id, paciente_id, data_hora, status)
                VALUES (%s, %s, %s, 'agendada')
            """, (medico_id, paciente_id, data_hora))

            conexao.commit()
            return cursor.lastrowid

        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def get_by_id(consulta_id):
        conexao = conectar()
        cursor = conexao.cursor(dictionary=True)

        try:
            cursor.execute("""
                SELECT *
                FROM consultas
                WHERE id = %s
            """, (consulta_id,))

            return cursor.fetchone()

        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def listar_por_medico(medico_id):
        conexao = conectar()
        cursor = conexao.cursor(dictionary=True)

        try:
            cursor.execute("""
                SELECT *
                FROM consultas
                WHERE medico_id = %s
                ORDER BY data_hora ASC
            """, (medico_id,))

            return cursor.fetchall()

        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def listar_por_paciente(paciente_id):
        conexao = conectar()
        cursor = conexao.cursor(dictionary=True)

        try:
            cursor.execute("""
                SELECT *
                FROM consultas
                WHERE paciente_id = %s
                ORDER BY data_hora ASC
            """, (paciente_id,))

            return cursor.fetchall()

        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def marcar_concluida(consulta_id):
        conexao = conectar()
        cursor = conexao.cursor()

        try:
            cursor.execute("""
                UPDATE consultas
                SET status = 'concluida'
                WHERE id = %s
            """, (consulta_id,))

            conexao.commit()
            return cursor.rowcount > 0

        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def cancelar_consulta(consulta_id, usuario_id, tipo_usuario):
        conexao = conectar()
        cursor = conexao.cursor(dictionary=True)

        try:
            cursor.execute("""
                SELECT *
                FROM consultas
                WHERE id = %s
            """, (consulta_id,))

            consulta = cursor.fetchone()

            if not consulta:
                return "nao_existe"

            if consulta["status"] != "agendada":
                return "nao_permite"

            if tipo_usuario == "medico":
                if consulta["medico_id"] != usuario_id:
                    return "negado"

            elif tipo_usuario == "paciente":
                if consulta["paciente_id"] != usuario_id:
                    return "negado"

            cursor2 = conexao.cursor()
            cursor2.execute("""
                UPDATE consultas
                SET status = 'cancelada'
                WHERE id = %s
            """, (consulta_id,))
            conexao.commit()

            return "ok"

        finally:
            cursor.close()
            conexao.close()
    
    @staticmethod
    def horario_disponivel(medico_id, data_hora):
        conexao = conectar()
        cursor = conexao.cursor()

        try:
            cursor.execute("""
                SELECT COUNT(*)
                FROM consultas
                WHERE medico_id = %s
                AND data_hora = %s
                AND status = 'agendada'
            """, (medico_id, data_hora))

            qtd = cursor.fetchone()[0]
            return qtd == 0

        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def paciente_tem_choque(paciente_id, data_hora):
        conexao = conectar()
        cursor = conexao.cursor()

        try:
            cursor.execute("""
                SELECT COUNT(*)
                FROM consultas
                WHERE paciente_id = %s
                AND data_hora = %s
                AND status = 'agendada'
            """, (paciente_id, data_hora))

            qtd = cursor.fetchone()[0]
            return qtd > 0

        finally:
            cursor.close()
            conexao.close()
