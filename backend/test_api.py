import requests
import json

url = "http://127.0.0.1:8000/students/"
headers = {"Content-Type": "application/json"}
data = {
    "name": "Jane Doe",
    "email": "jane@example.com",
    "interests": ["Physics", "Math"],
    "skills": ["Calculus", "Analysis"],
    "goals": "Become a scientist"
}

try:
    response = requests.post(url, headers=headers, json=data)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
except Exception as e:
    print(f"Error: {e}")
