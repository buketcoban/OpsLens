resource "aws_s3_bucket" "opslens_reports" {
  bucket = var.reports_bucket_name

  tags = {
    Name        = var.reports_bucket_name
    Project     = var.project_name
    Environment = var.environment
  }
}
