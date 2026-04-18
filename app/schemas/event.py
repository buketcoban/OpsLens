from pydantic import BaseModel
from typing import Dict


class IncidentEvent(BaseModel):
    source: str
    detail_type: str
    detail: Dict[str, str]
