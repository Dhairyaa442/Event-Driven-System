import requests
import uuid
import time

URL = "http://127.0.0.1:8000/submit"

for i in range(50):
    payload = {
        "id": str(uuid.uuid4()),
        "value": i
    }

    res = requests.post(URL, json=payload)
    print(res.json())

    time.sleep(0.05)  