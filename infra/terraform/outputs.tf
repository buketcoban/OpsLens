output "reports_bucket_name" {
  description = "Name of the OpsLens reports bucket"
  value       = aws_s3_bucket.opslens_reports.bucket
}

output "reports_bucket_arn" {
  description = "ARN of the OpsLens reports bucket"
  value       = aws_s3_bucket.opslens_reports.arn
}
