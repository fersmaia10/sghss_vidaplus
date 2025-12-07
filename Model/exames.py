from dataclasses import dataclass
from typing import Optional
from datetime import date, datetime

@dataclass
class Exame:
    id: Optional[int]
    paciente_id: int
    tipo: Optional[str]
    resultado: Optional[str]
    data_exame: Optional[date]
    criado_em: Optional[datetime] = None
