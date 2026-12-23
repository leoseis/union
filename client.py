import uuid
import requests
BASE = "http://127.0.0.1:8000/api"
HEADERS = {"X-API-Key": "fortress-123"}
response = requests.get(
    BASE + "/balance/001/", headers=HEADERS, timeout=10
)
print("Balance:", response.status_code, response.json())
key = str(uuid.uuid4())
body = {
    "source": "001",
    "destination": "002",
    "amount": "5000.00"
}
for attempt in range(2):
    headers = dict(HEADERS)
    headers["Idempotency-Key"] = key
    response = requests.post(
        BASE + "/transfer/",
        json=body,
        headers=headers,
        timeout=10
    )
    print("Transfer", attempt + 1, response.status_code, response.json())
response = requests.get(
    BASE + "/balance/001/", headers=HEADERS, timeout=10
)
print("Balance now:", response.json()["balance"])
