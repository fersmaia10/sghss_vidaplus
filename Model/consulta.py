from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Consulta:
    id: Optional[int]
    paciente_id: int
    profissional_id: int
    data_hora: datetime
    tipo: str = "presencial"
    status: str = "agendada"
    criado_em: Optional[datetime] = None
