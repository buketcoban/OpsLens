import json
import boto3

from app.config import settings
from app.schemas.report import IncidentReport


def get_s3_client():
    return boto3.client(
        "s3",
        region_name=settings.aws_region,
        aws_access_key_id=settings.aws_access_key_id,
        aws_secret_access_key=settings.aws_secret_access_key,
        endpoint_url=settings.aws_endpoint_url,
    )


def build_report_key(report: IncidentReport) -> str:
    return f"reports/{report.incident_id}.json"


def upload_report_s3(report: IncidentReport) -> str:
    s3 = get_s3_client()
    key = build_report_key(report)

    payload = json.dumps(report.model_dump(), indent=2, ensure_ascii=False)

    s3.put_object(
        Bucket=settings.reports_bucket,
        Key=key,
        Body=payload.encode("utf-8"),
        ContentType="application/json",
    )

    return key
