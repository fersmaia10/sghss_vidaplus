from dataclasses import dataclass
from typing import Optional
from datetime import datetime

@dataclass
class Prontuario:
    id: Optional[int]
    consulta_id: Optional[int]
    paciente_id: int
    profissional_id: int
    anotacoes: str
    prescricao: Optional[str]
    criado_em: Optional[datetime] = None
