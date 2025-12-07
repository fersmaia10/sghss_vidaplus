import mysql.connector
from database.connection import conectar
from Model.usuario import Usuario
import bcrypt
from typing import Optional, List
import logging

logger = logging.getLogger("sghss.user_repo")
logger.setLevel(logging.INFO)
logger.addHandler(logging.FileHandler("sghss_user_repo.log"))

class UsuarioRepositorio:

    @staticmethod
    def criar_usuario(usuario):
        conexao = conectar()
        cursor = conexao.cursor()
        try:
            sql = """
                INSERT INTO usuarios 
                (nome, cpf, email, senha, telefone, perfil, conselho, especialidade, unidade_id)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            cursor.execute(sql, (
                usuario.nome,
                usuario.cpf,
                usuario.email,
                usuario.senha,
                usuario.telefone,
                usuario.perfil,
                usuario.conselho,
                usuario.especialidade,
                usuario.unidade_id              # <-- ESSENCIAL
            ))
            conexao.commit()
            return cursor.lastrowid

        except mysql.connector.IntegrityError as e:
            if e.errno == 1062:
                print("Erro: Este e-mail já está cadastrado no sistema.")
                return None
            else:
                print("Erro inesperado ao cadastrar usuário:", e)
                return None

        finally:
            cursor.close()
            conexao.close()
            
    @staticmethod
    def find_by_email(email: str) -> Optional[Usuario]:
        conexao = conectar()
        try:
            cursor = conexao.cursor(dictionary=True)
            cursor.execute("SELECT * FROM usuarios WHERE email = %s", (email,))
            resultado = cursor.fetchone()
            if resultado:
                return Usuario(
                    id=resultado.get('id'),
                    nome=resultado.get('nome'),
                    cpf=resultado.get('cpf'),
                    email=resultado.get('email'),
                    senha=resultado.get('senha'),
                    telefone=resultado.get('telefone'),
                    perfil=resultado.get('perfil'),
                    conselho=resultado.get('conselho'),
                    especialidade=resultado.get('especialidade'),
                    unidade_id=resultado.get('unidade_id'),      # <-- ESSENCIAL
                    criado_em=resultado.get('criado_em'),
                    atualizado_em=resultado.get('atualizado_em')
                )
            return None
        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def find_by_id(usuario_id: int) -> Optional[Usuario]:
        conexao = conectar()
        try:
            cursor = conexao.cursor(dictionary=True)
            cursor.execute("SELECT * FROM usuarios WHERE id = %s", (usuario_id,))
            resultado = cursor.fetchone()
            if resultado:
                return Usuario(
                    id=resultado.get('id'),
                    nome=resultado.get('nome'),
                    cpf=resultado.get('cpf'),
                    email=resultado.get('email'),
                    senha=resultado.get('senha'),
                    telefone=resultado.get('telefone'),
                    perfil=resultado.get('perfil'),
                    conselho=resultado.get('conselho'),
                    especialidade=resultado.get('especialidade'),
                    unidade_id=resultado.get('unidade_id'),      # <-- ESSENCIAL
                    criado_em=resultado.get('criado_em'),
                    atualizado_em=resultado.get('atualizado_em')
                )
            return None
        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def verify_password(email: str, plain_password: str) -> Optional[Usuario]:
        usuario = UsuarioRepositorio.find_by_email(email)
        if not usuario:
            return None
        
        if bcrypt.checkpw(plain_password.encode('utf-8'), usuario.senha.encode('utf-8')):
            return usuario
        return None

    @staticmethod
    def hash_password(plain_password: str) -> str:
        hashed = bcrypt.hashpw(plain_password.encode('utf-8'), bcrypt.gensalt())
        return hashed.decode('utf-8')

    @staticmethod
    def listar_medicos_unidade(unidade_id):
        conexao = conectar()
        cursor = conexao.cursor(dictionary=True)
        try:
            cursor.execute("""
                SELECT id, nome, email, especialidade
                FROM usuarios
                WHERE unidade_id = %s AND perfil = 'medico'
                ORDER BY nome
            """, (unidade_id,))
            return cursor.fetchall()
        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def listar_profissionais_unidade(unidade_id):
        conexao = conectar()
        cursor = conexao.cursor(dictionary=True)
        try:
            cursor.execute("""
                SELECT id, nome, email, perfil, especialidade
                FROM usuarios
                WHERE unidade_id = %s AND perfil IN ('medico','profissional')
                ORDER BY nome
            """, (unidade_id,))
            return cursor.fetchall()
        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def listar_pacientes_unidade(unidade_id):
        conexao = conectar()
        cursor = conexao.cursor(dictionary=True)
        try:
            cursor.execute("""
                SELECT id, nome, email, telefone
                FROM usuarios
                WHERE unidade_id = %s AND perfil = 'paciente'
                ORDER BY nome
            """, (unidade_id,))
            return cursor.fetchall()
        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def usuario_da_unidade(user_id, unidade_id):
        conexao = conectar()
        cursor = conexao.cursor()
        try:
            cursor.execute("""
                SELECT COUNT(*)
                FROM usuarios
                WHERE id = %s AND unidade_id = %s
            """, (user_id, unidade_id))
            return cursor.fetchone()[0] == 1
        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def definir_unidade(user_id, unidade_id):
        conexao = conectar()
        cursor = conexao.cursor()
        try:
            cursor.execute("""
                UPDATE usuarios
                SET unidade_id = %s
                WHERE id = %s
            """, (unidade_id, user_id))
            conexao.commit()
            return cursor.rowcount > 0
        finally:
            cursor.close()
            conexao.close()
    @staticmethod
    def buscar_medicos_por_especialidade(unidade_id, termo):
        conexao = conectar()
        cursor = conexao.cursor(dictionary=True)
        try:
            cursor.execute("""
                SELECT id, nome, email, especialidade
                FROM usuarios
                WHERE perfil = 'medico'
                AND unidade_id = %s
                AND especialidade LIKE %s
                ORDER BY nome
            """, (unidade_id, f"%{termo}%"))
            return cursor.fetchall()
        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def buscar_paciente(cpf_or_nome):
        conn = conectar()
        cursor = conn.cursor(dictionary=True)
        try:
            termo = f"%{cpf_or_nome}%"
            cursor.execute("""
                SELECT id, nome, cpf, email, telefone
                FROM usuarios
                WHERE perfil = 'paciente'
                AND (cpf LIKE %s OR nome LIKE %s)
                ORDER BY nome
            """, (termo, termo))
            
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()