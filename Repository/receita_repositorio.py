import os
import hashlib
import json
from datetime import datetime
from database.connection import conectar
from Model.receita import Receita

RECEITAS_DIR = os.path.join(os.getcwd(), "receitas_files")
os.makedirs(RECEITAS_DIR, exist_ok=True)

LOCAL_SIGNATURE_SECRET = os.environ.get("SGHSS_SIGNATURE_SECRET", "placeholder-secret")

class ReceitaRepositorio:

    @staticmethod
    def criar_receita(receita: Receita) -> int:
        conn = conectar()
        cursor = conn.cursor()
        try:
            sql = """
                INSERT INTO receitas (consulta_id, paciente_id, medico_id, texto_prescricao, arquivo_path, hash_assinatura, status, chave_validacao)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """
            cursor.execute(sql, (
                receita.consulta_id,
                receita.paciente_id,
                receita.medico_id,
                receita.texto_prescricao,
                receita.arquivo_path,
                receita.hash_assinatura,
                receita.status,
                receita.chave_validacao
            ))
            conn.commit()
            return cursor.lastrowid
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def gerar_arquivo_receita(receita_id: int, conteudo_texto: str) -> str:
        """
        Gera arquivo .txt (pode ser trocado para PDF) e retorna o caminho.
        Nome: receitas_files/receita_{id}.txt
        """
        path = os.path.join(RECEITAS_DIR, f"receita_{receita_id}.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(conteudo_texto)
        return path

    @staticmethod
    def assinar_placeholder_e_atualizar(receita_id: int) -> dict:
        """
        Simula assinatura: gera um hash SHA256 do conteúdo do arquivo + secret.
        Atualiza registro com hash_assinatura, status='assinada' e chave_validacao (uuid-like).
        Retorna dict com os dados simulados.
        """
        conn = conectar()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT arquivo_path FROM receitas WHERE id = %s", (receita_id,))
            row = cursor.fetchone()
            if not row or not row.get("arquivo_path"):
                raise ValueError("Arquivo da receita não encontrado para assinatura.")

            arquivo = row["arquivo_path"]
            with open(arquivo, "rb") as f:
                content = f.read()

            ts = datetime.utcnow().isoformat()
            payload = content + (LOCAL_SIGNATURE_SECRET + ts).encode("utf-8")
            hash_assinatura = hashlib.sha256(payload).hexdigest()

            chave_validacao = hashlib.sha1((hash_assinatura + ts).encode("utf-8")).hexdigest()

            cursor2 = conn.cursor()
            cursor2.execute("""
                UPDATE receitas
                SET hash_assinatura = %s, status = 'assinada', chave_validacao = %s, atualizado_em = CURRENT_TIMESTAMP
                WHERE id = %s
            """, (hash_assinatura, chave_validacao, receita_id))
            conn.commit()

            return {
                "receita_id": receita_id,
                "hash_assinatura": hash_assinatura,
                "chave_validacao": chave_validacao,
                "assinada_em": ts
            }

        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def get_by_id(receita_id: int):
        conn = conectar()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM receitas WHERE id = %s", (receita_id,))
            return cursor.fetchone()
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def criar_e_assinar_simples(consulta_id: int, paciente_id: int, medico_id: int, texto_prescricao: str):
        """
        Conveniência: cria receita com status pendente, gera arquivo, assina placeholder e atualiza.
        Retorna o registro final (dict).
        """
        r = Receita(
            id=None,
            consulta_id=consulta_id,
            paciente_id=paciente_id,
            medico_id=medico_id,
            texto_prescricao=texto_prescricao,
            arquivo_path=None,
            hash_assinatura=None,
            status="pendente"
        )
        rid = ReceitaRepositorio.criar_receita(r)

        conteudo = ReceitaRepositorio._formatar_texto_receita(rid, r)
        arquivo = ReceitaRepositorio.gerar_arquivo_receita(rid, conteudo)

        conn = conectar()
        cursor = conn.cursor()
        try:
            cursor.execute("UPDATE receitas SET arquivo_path = %s WHERE id = %s", (arquivo, rid))
            conn.commit()
        finally:
            cursor.close()
            conn.close()

        assinatura = ReceitaRepositorio.assinar_placeholder_e_atualizar(rid)

        return ReceitaRepositorio.get_by_id(rid)

    @staticmethod
    def _formatar_texto_receita(receita_id: int, receita_obj: Receita) -> str:
        """
        Formata o texto básico da receita. Pode ser trocado para HTML/PDF facilmente.
        """
        lines = []
        lines.append("=== RECEITA DIGITAL - SGHSS VidaPlus ===")
        lines.append(f"Receita ID: {receita_id}")
        lines.append(f"Consulta ID: {receita_obj.consulta_id}")
        lines.append(f"Médico ID: {receita_obj.medico_id}")
        lines.append(f"Paciente ID: {receita_obj.paciente_id}")
        lines.append("")
        lines.append("Prescrição:")
        lines.append(receita_obj.texto_prescricao)
        lines.append("")
        lines.append("--------------------------------------------------")
        lines.append("Assinatura: (placeholder digital)")
        lines.append("Esta assinatura é gerada localmente para fins de desenvolvimento.")
        return "\n".join(lines)
