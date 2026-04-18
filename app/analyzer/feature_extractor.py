from statistics import mean
from app.schemas.incident import Incident
from app.schemas.features import FeatureValue, ExtractedFeatures


def calculate_feature(values: list[float], anomaly_threshold_pct: float = 20.0) -> FeatureValue:
    baseline_values = values[:-1]
    current_value = values[-1]

    baseline = mean(baseline_values)
    delta_absolute = current_value - baseline

    if baseline == 0:
        delta_pct = 0.0
    else:
        delta_pct = (delta_absolute / baseline) * 100

    if current_value > values[-2]:
        trend = "up"
    elif current_value < values[-2]:
        trend = "down"
    else:
        trend = "flat"

    anomaly = abs(delta_pct) >= anomaly_threshold_pct

    return FeatureValue(
        baseline=round(baseline, 2),
        current=round(current_value, 2),
        delta_absolute=round(delta_absolute, 2),
        delta_pct=round(delta_pct, 2),
        trend=trend,
        anomaly=anomaly,
    )


def extract_features(incident: Incident) -> ExtractedFeatures:
    cpu = calculate_feature(incident.metrics_window.cpu_utilization.values, anomaly_threshold_pct=25.0)
    memory = calculate_feature(incident.metrics_window.memory_utilization.values, anomaly_threshold_pct=20.0)
    latency = calculate_feature(incident.metrics_window.p95_latency_ms.values, anomaly_threshold_pct=25.0)
    request_count = calculate_feature(incident.metrics_window.request_count.values, anomaly_threshold_pct=25.0)
    error_rate = calculate_feature(incident.metrics_window.error_rate_pct.values, anomaly_threshold_pct=30.0)
    db_latency = calculate_feature(incident.metrics_window.db_latency_ms.values, anomaly_threshold_pct=25.0)

    anomaly_count = sum([
        cpu.anomaly,
        memory.anomaly,
        latency.anomaly,
        request_count.anomaly,
        error_rate.anomaly,
        db_latency.anomaly,
    ])

    multi_signal_anomaly = anomaly_count >= 2
    isolated_anomaly = anomaly_count == 1

    summary_parts = []

    if cpu.anomaly:
        summary_parts.append(f"CPU {cpu.trend} ({cpu.delta_pct}%)")
    if memory.anomaly:
        summary_parts.append(f"memory {memory.trend} ({memory.delta_pct}%)")
    if latency.anomaly:
        summary_parts.append(f"p95 latency {latency.trend} ({latency.delta_pct}%)")
    if request_count.anomaly:
        summary_parts.append(f"request count {request_count.trend} ({request_count.delta_pct}%)")
    if error_rate.anomaly:
        summary_parts.append(f"error rate {error_rate.trend} ({error_rate.delta_pct}%)")
    if db_latency.anomaly:
        summary_parts.append(f"DB latency {db_latency.trend} ({db_latency.delta_pct}%)")

    if not summary_parts:
        feature_summary = "No significant anomalies detected."
    else:
        feature_summary = "; ".join(summary_parts)

    return ExtractedFeatures(
        incident_id=incident.incident_id,
        cpu_utilization=cpu,
        memory_utilization=memory,
        p95_latency_ms=latency,
        request_count=request_count,
        error_rate_pct=error_rate,
        db_latency_ms=db_latency,
        multi_signal_anomaly=multi_signal_anomaly,
        isolated_anomaly=isolated_anomaly,
        feature_summary=feature_summary,
    )
