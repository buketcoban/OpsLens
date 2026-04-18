from app.schemas.incident import Incident
from app.schemas.report import IncidentReport
from app.analyzer.feature_extractor import extract_features
from app.analyzer.rule_engine import build_hypothesis
from app.llm.synthesizer import synthesize_incident_report


def analyze_incident(incident: Incident) -> IncidentReport:
    features = extract_features(incident)
    hypothesis = build_hypothesis(features)
    report = synthesize_incident_report(incident, features, hypothesis)
    return report
