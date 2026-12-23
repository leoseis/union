import time
import requests
BASE = "http://127.0.0.1:8000/api"
HEADERS = {"X-API-Key": "fortress-123"}
for call_number in range(1, 15):
    wait = 1
    while True:
        response = requests.get(
            BASE + "/balance/001/",
            headers=HEADERS,
            timeout=10
        )
        if response.status_code != 429:
            break
        print("Call", call_number, "limited, waiting", wait, "s")
        time.sleep(wait)
        wait = min(wait * 2, 5)
    print("Call", call_number, "->", response.status_code)