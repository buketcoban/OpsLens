from pydantic import BaseModel


class FeatureValue(BaseModel):
    baseline: float
    current: float
    delta_absolute: float
    delta_pct: float
    trend: str
    anomaly: bool


class ExtractedFeatures(BaseModel):
    incident_id: str

    cpu_utilization: FeatureValue
    memory_utilization: FeatureValue
    p95_latency_ms: FeatureValue
    request_count: FeatureValue
    error_rate_pct: FeatureValue
    db_latency_ms: FeatureValue

    multi_signal_anomaly: bool
    isolated_anomaly: bool
    feature_summary: str
