from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Usuario:
    id: Optional[int]
    nome: str
    cpf: Optional[str]
    email: str
    senha: str
    telefone: Optional[str]
    perfil: str
    conselho: Optional[str] = None
    especialidade: Optional[str] = None
    unidade_id: Optional[int] = None
    criado_em: Optional[datetime] = None
    atualizado_em: Optional[datetime] = None