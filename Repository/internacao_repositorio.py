from database.connection import conectar

class InternacaoRepositorio:

    @staticmethod
    def internar(paciente_id, leito_id, profissional_id):
        conexao = conectar()
        cursor = conexao.cursor()
        try:
            cursor.execute("""
                INSERT INTO internacoes (paciente_id, leito_id, profissional_id, data_entrada, status)
                VALUES (%s, %s, %s, NOW(), 'ativa')
            """, (paciente_id, leito_id, profissional_id))

            conexao.commit()
            return cursor.lastrowid

        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def ja_esta_internado(paciente_id):
        conexao = conectar()
        cursor = conexao.cursor()
        try:
            cursor.execute("""
                SELECT COUNT(*) 
                FROM internacoes
                WHERE paciente_id = %s AND status = 'ativa'
            """, (paciente_id,))

            return cursor.fetchone()[0] > 0

        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def listar_pacientes_unidade(unidade_id):
        conexao = conectar()
        cursor = conexao.cursor(dictionary=True)
        try:
            cursor.execute("""
                SELECT 
                    i.id AS internacao_id,
                    u.id AS paciente_id,
                    u.nome AS paciente_nome,
                    a.nome AS ala_nome,
                    l.numero AS leito_numero,
                    l.id AS leito_id,
                    i.status,
                    i.data_entrada
                FROM internacoes i
                JOIN usuarios u ON u.id = i.paciente_id
                JOIN leitos l ON l.id = i.leito_id
                JOIN alas a ON a.id = l.ala_id
                WHERE a.unidade_id = %s AND i.status = 'ativa'
                ORDER BY a.nome, l.numero
            """, (unidade_id,))

            return cursor.fetchall()

        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def transferir(internacao_id, novo_leito_id):
        conexao = conectar()
        cursor = conexao.cursor()
        try:
            cursor.execute("SELECT ocupado FROM leitos WHERE id = %s", (novo_leito_id,))
            resultado = cursor.fetchone()

            if not resultado or resultado[0] == 1:
                return False

            cursor.execute("""
                SELECT leito_id 
                FROM internacoes 
                WHERE id = %s AND status='ativa'
            """, (internacao_id,))
            
            atual = cursor.fetchone()
            if not atual:
                return False

            leito_atual = atual[0]

            cursor.execute("""
                UPDATE leitos 
                SET ocupado=0, paciente_id=NULL 
                WHERE id=%s
            """, (leito_atual,))

            cursor.execute("""
                UPDATE leitos 
                SET ocupado=1 
                WHERE id=%s
            """, (novo_leito_id,))

            cursor.execute("""
                UPDATE internacoes 
                SET leito_id = %s
                WHERE id = %s
            """, (novo_leito_id, internacao_id))

            conexao.commit()
            return True

        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def registrar_alta(internacao_id):
        conexao = conectar()
        cursor = conexao.cursor()
        try:
            cursor.execute("SELECT leito_id FROM internacoes WHERE id = %s", (internacao_id,))
            resultado = cursor.fetchone()

            if not resultado:
                return False

            leito_id = resultado[0]

            cursor.execute("""
                UPDATE internacoes
                SET status = 'alta', data_alta = NOW()
                WHERE id = %s
            """, (internacao_id,))

            cursor.execute("""
                UPDATE leitos
                SET ocupado = 0, paciente_id = NULL
                WHERE id = %s
            """, (leito_id,))

            conexao.commit()
            return True

        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def registrar_evolucao(internacao_id, profissional_id, texto):
        conexao = conectar()
        cursor = conexao.cursor()
        try:
            cursor.execute("""
                INSERT INTO evolucoes (internacao_id, profissional_id, texto, criado_em)
                VALUES (%s, %s, %s, NOW())
            """, (internacao_id, profissional_id, texto))

            conexao.commit()
            return cursor.lastrowid

        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def listar_evolucoes(internacao_id):
        conexao = conectar()
        cursor = conexao.cursor(dictionary=True)
        try:
            cursor.execute("""
                SELECT 
                    e.texto,
                    e.criado_em,
                    u.nome AS profissional_nome
                FROM evolucoes e
                JOIN usuarios u ON u.id = e.profissional_id
                WHERE e.internacao_id = %s
                ORDER BY e.criado_em DESC
            """, (internacao_id,))
            return cursor.fetchall()
        finally:
            cursor.close()
            conexao.close()
