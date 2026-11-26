variable "aws_region" {
  description = "AWS region to deploy resources"
  type        = string
  default     = "us-east-1"
}

variable "cluster_name" {
  description = "Name of the EKS cluster"
  type        = string
  default     = "abdu-devops-sandbox-eks"
}

variable "github_repo_path" {
  description = "GitHub repository path for OIDC"
  type        = string
  default     = "abdu-ibra/zero-trust-k8s-gitops" 
}