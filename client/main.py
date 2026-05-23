import requests
import sys
import os

# Load configuration
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
try:
    from config import ORCHESTRATOR_ENDPOINT, NUM_REQUESTS
except ImportError:
    print("ERROR: config.py not found. Please copy config_template.py to config.py and update with your settings.")
    sys.exit(1)

# Endpoint URL
url = ORCHESTRATOR_ENDPOINT

# Number of requests to send
num_requests = NUM_REQUESTS

def send_requests(url, num_requests):
    for i in range(num_requests):
        response = requests.get(url)
        print(f'Request {i+1}: Status Code: {response.status_code}, Response: {response.text}')

# Calling the function to send requests
send_requests(url, num_requests)
