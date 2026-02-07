import requests
import json

# Replace with your API Gateway URL and API Key after deployment
API_URL = "https://YOUR_API_ID.execute-api.us-east-1.amazonaws.com/prod/mcp"
API_KEY = "YOUR_API_KEY"  # Get from AWS Console: API Gateway > API Keys

headers = {"x-api-key": API_KEY}

# List available tools
response = requests.post(API_URL, json={"method": "tools/list"}, headers=headers)
print("Available tools:", response.json())

# Call retrieve_documents tool
response = requests.post(API_URL, json={
    "method": "tools/call",
    "params": {
        "name": "retrieve_documents",
        "arguments": {"query": "plan N"}
    }
}, headers=headers)
print("Result:", response.json())
