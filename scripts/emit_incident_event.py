import json
import sys

from app.schemas.event import IncidentEvent

incident_id = sys.argv[1] if len(sys.argv) > 1 else "inc-001"

event = IncidentEvent(
    source="opslens.simulator",
    detail_type="monitoring.incident.detected",
    detail={
        "incident_id": incident_id,
        "service": "checkout-api",
        "environment": "dev",
    },
)

print(event.model_dump_json(indent=2))
