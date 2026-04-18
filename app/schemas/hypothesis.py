from pydantic import BaseModel
from typing import List


class HypothesisResult(BaseModel):
    incident_id: str
    severity_hint: str
    root_cause_candidates: List[str]
    false_positive_likelihood: str
    review_required: bool
    reasoning_notes: List[str]
