variable "environment" {
  type = string
  validation {
    condition     = contains(["test", "staging", "production"], var.environment)
    error_message = "environment must be test, staging or production."
  }
}

variable "releases" {
  description = "Image version running in each colour."
  type        = map(string)
  default = {
    blue  = "moorpermit-service:1.0.0"
    green = "moorpermit-service:1.1.0"
  }
}
