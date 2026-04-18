from app.schemas.features import ExtractedFeatures
from app.schemas.hypothesis import HypothesisResult


def build_hypothesis(features: ExtractedFeatures) -> HypothesisResult:
    candidates = []
    reasoning_notes = []
    severity_hint = "low"
    false_positive_likelihood = "low"
    review_required = False

    cpu = features.cpu_utilization
    memory = features.memory_utilization
    latency = features.p95_latency_ms
    request_count = features.request_count
    error_rate = features.error_rate_pct
    db_latency = features.db_latency_ms

    if cpu.anomaly and request_count.anomaly and latency.anomaly:
        candidates.append("traffic_spike")
        reasoning_notes.append("CPU, request count, and latency increased together")
        severity_hint = "high"

    if cpu.anomaly and not request_count.anomaly and error_rate.anomaly:
        candidates.append("bad_deployment")
        reasoning_notes.append("CPU increased while request volume stayed near baseline and error rate increased")
        severity_hint = "high"

    if memory.anomaly and not request_count.anomaly:
        candidates.append("memory_leak")
        reasoning_notes.append("Memory increased continuously while traffic stayed near baseline")
        severity_hint = "medium"

    if latency.anomaly and db_latency.anomaly and not request_count.anomaly:
        candidates.append("db_bottleneck")
        reasoning_notes.append("Latency and DB latency increased together while request volume stayed stable")
        severity_hint = "high"

    if cpu.anomaly and not latency.anomaly and not error_rate.anomaly and not request_count.anomaly:
        candidates.append("false_positive")
        reasoning_notes.append("CPU anomaly appeared in isolation without clear user-facing degradation")
        false_positive_likelihood = "high"
        severity_hint = "low"

    if cpu.anomaly and not latency.anomaly and not error_rate.anomaly and not request_count.anomaly and features.isolated_anomaly:
        candidates.append("scheduled_batch_job")
        reasoning_notes.append("Short-lived isolated CPU anomaly may indicate internal scheduled workload")
        false_positive_likelihood = "medium"

    if latency.anomaly and not request_count.anomaly and not cpu.anomaly and not db_latency.anomaly:
        candidates.append("latency_only_anomaly")
        reasoning_notes.append("Latency increased without matching traffic or CPU anomaly")
        severity_hint = "medium"
        review_required = True

    if not candidates:
        candidates.append("unknown")
        reasoning_notes.append("No rule matched strongly")
        review_required = True
        false_positive_likelihood = "medium"

    # dedupe while preserving order
    seen = set()
    unique_candidates = []
    for c in candidates:
        if c not in seen:
            unique_candidates.append(c)
            seen.add(c)

    return HypothesisResult(
        incident_id=features.incident_id,
        severity_hint=severity_hint,
        root_cause_candidates=unique_candidates,
        false_positive_likelihood=false_positive_likelihood,
        review_required=review_required,
        reasoning_notes=reasoning_notes,
    )
