terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.aws_region
}

# ECR Repository for the application image
resource "aws_ecr_repository" "app_repo" {
  name                 = "abdu-auth-api"
  image_tag_mutability = "MUTABLE"
  force_delete         = true # Allows clean teardown for the portfolio

  image_scanning_configuration {
    scan_on_push = true
  }
}