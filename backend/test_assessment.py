import requests
import json

base_url = "http://127.0.0.1:8000/assessments"
headers = {"Content-Type": "application/json"}

# Test RIASEC
riasec_data = {
    "answers": {
        "q1": "Realistic",
        "q2": "Artistic",
        "q3": "Investigative",
        "q4": "Realistic"
    }
}
try:
    print("Testing RIASEC Assessment...")
    resp = requests.post(f"{base_url}/riasec", headers=headers, json=riasec_data)
    print(f"Status: {resp.status_code}")
    print(f"Response: {resp.json()}")
except Exception as e:
    print(f"RIASEC Error: {e}")

# Test Skills
skills_data = {
    "skills": ["python", "math"]
}
try:
    print("\nTesting Skills Assessment...")
    resp = requests.post(f"{base_url}/skills", headers=headers, json=skills_data)
    print(f"Status: {resp.status_code}")
    print(f"Response: {resp.json()}")
except Exception as e:
    print(f"Skills Error: {e}")
