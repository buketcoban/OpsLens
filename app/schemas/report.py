from pydantic import BaseModel
from typing import List


class IncidentReport(BaseModel):
    incident_id: str
    summary: str
    severity: str
    probable_causes: List[str]
    confidence: float
    recommended_next_steps: List[str]
    review_required: bool
