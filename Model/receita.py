from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Receita:
    id: Optional[int]
    consulta_id: int
    paciente_id: int
    medico_id: int
    texto_prescricao: str
    arquivo_path: Optional[str] = None
    hash_assinatura: Optional[str] = None
    status: Optional[str] = "pendente"
    chave_validacao: Optional[str] = None
    criado_em: Optional[datetime] = None
    atualizado_em: Optional[datetime] = None
