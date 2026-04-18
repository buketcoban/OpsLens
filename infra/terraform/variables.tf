variable "aws_region" {
  description = "AWS region for local emulator"
  type        = string
  default     = "us-east-1"
}

variable "reports_bucket_name" {
  description = "Name of the OpsLens reports bucket"
  type        = string
  default     = "opslens-reports"
}

variable "project_name" {
  description = "Project name tag"
  type        = string
  default     = "OpsLens"
}

variable "environment" {
  description = "Environment name"
  type        = string
  default     = "dev"
}
