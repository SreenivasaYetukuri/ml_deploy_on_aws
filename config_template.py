# Configuration Template
# Copy this file to config.py and fill in your actual values
# config.py will be ignored by git to keep secrets safe

# AWS Configuration
AWS_ACCOUNT_ID = "YOUR_AWS_ACCOUNT_ID_HERE"  # Your AWS account ID (12 digits)
AWS_REGION = "us-east-1"  # AWS region
AWS_ROLE_NAME = "LabRole"  # IAM role name for EC2 instances

# Orchestrator Configuration
ORCHESTRATOR_ENDPOINT = "http://localhost:80/new_request"  # Default for local testing
# For AWS deployment, update to: "http://ORCHESTRATOR_PUBLIC_DNS:80/new_request"

# Client Configuration
NUM_REQUESTS = 500  # Number of requests to send from client

# EC2 Configuration
INSTANCE_TYPE = "m4.large"
WORKER_INSTANCE_COUNT = 4
EBS_VOLUME_SIZE = 32  # in GB
KEY_PAIR_NAME = "MyKeyPair"
SECURITY_GROUP_NAME = "MySecurityGroup"
VPC_CIDR = "10.0.0.0/16"
SUBNET_CIDR = "10.0.1.0/24"
