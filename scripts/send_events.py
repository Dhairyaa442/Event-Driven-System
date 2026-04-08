import requests
import random
import time

URL = "http://127.0.0.1:8000/submit"

for i in range(20):
    payload = {
        "device_id": f"sensor_{random.randint(1, 5)}",
        "temperature": round(random.uniform(15, 45), 2),
        "humidity": random.randint(20, 90),
        "timestamp": int(time.time())
    }

    res = requests.post(URL, json=payload)
    try:
        print(res.json())
    except:
        print("Response:", res.text)

    time.sleep(0.1)