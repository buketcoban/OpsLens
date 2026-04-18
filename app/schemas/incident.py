from pydantic import BaseModel
from typing import List, Dict


class MetricSeries(BaseModel):
    values: List[float]


class MetricsWindow(BaseModel):
    cpu_utilization: MetricSeries
    memory_utilization: MetricSeries
    p95_latency_ms: MetricSeries
    request_count: MetricSeries
    error_rate_pct: MetricSeries
    db_latency_ms: MetricSeries


class AlarmContext(BaseModel):
    alarm_name: str
    triggered: bool
    trigger_reason: str


class GroundTruth(BaseModel):
    scenario: str
    expected_severity: str
    expected_root_cause: str


class Incident(BaseModel):
    incident_id: str
    service: str
    environment: str
    metrics_window: MetricsWindow
    alarm_context: AlarmContext
    ground_truth: GroundTruth
