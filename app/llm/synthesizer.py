import json

from app.schemas.incident import Incident
from app.schemas.features import ExtractedFeatures
from app.schemas.hypothesis import HypothesisResult
from app.schemas.report import IncidentReport
from app.llm.prompt_builder import build_incident_prompt
from app.llm.ollama_client import generate_with_ollama


def synthesize_incident_report(
    incident: Incident,
    features: ExtractedFeatures,
    hypothesis: HypothesisResult,
) -> IncidentReport:
    prompt = build_incident_prompt(incident, features, hypothesis)
    raw_response = generate_with_ollama(prompt)

    try:
        parsed = json.loads(raw_response)
        return IncidentReport(**parsed)
    except Exception:
        return IncidentReport(
            incident_id=incident.incident_id,
            summary="LLM response could not be parsed reliably. Falling back to safe report.",
            severity=hypothesis.severity_hint,
            probable_causes=hypothesis.root_cause_candidates,
            confidence=0.3,
            recommended_next_steps=[
                "Review the extracted features and rule-based hypothesis manually",
                "Check recent service changes and relevant dashboards",
                "Escalate for human review if the incident remains unclear"
            ],
            review_required=True,
        )
