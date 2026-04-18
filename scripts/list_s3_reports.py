from app.storage.s3_store import get_s3_client
from app.config import settings

s3 = get_s3_client()

response = s3.list_objects_v2(
    Bucket=settings.reports_bucket,
    Prefix="reports/"
)

contents = response.get("Contents", [])

if not contents:
    print("No reports found in S3.")
else:
    for obj in contents:
        print(obj["Key"])
