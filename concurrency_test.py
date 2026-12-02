
import json
import urllib.request
import urllib.error
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

BASE_URL = "http://127.0.0.1:8000"
EVENT_ID = 4

def post_json(path, data, token=None):
    body = json.dumps(data).encode()
    headers = {"Content-Type": "application/json"}

    if token:
        headers["Authorization"] = f"Bearer {token}"

    request = urllib.request.Request(
        BASE_URL + path,
        data=body,
        headers=headers,
        method="POST"
    )

    try:
        with urllib.request.urlopen(request) as response:
            return response.status, json.loads(response.read())
    except urllib.error.HTTPError as error:
        return error.code, json.loads(error.read())

def login(email, password):
    status, data = post_json(
        "/auth/login",
        {"email": email, "password": password}
    )
    if status != 200:
        raise Exception(f"Login failed: {status} {data}")
    return data["access_token"]

token1 = login("customer@seatsure.com", "Customer@12345")
token2 = login("customer2@seatsure.com", "Customer2@12345")

barrier = Barrier(2)

def reserve(token):
    barrier.wait()
    return post_json(
        "/holds/",
        {"event_id": EVENT_ID, "seats": 1},
        token
    )

with ThreadPoolExecutor(max_workers=2) as executor:
    future1 = executor.submit(reserve, token1)
    future2 = executor.submit(reserve, token2)

    results = [future1.result(), future2.result()]

for number, (status, data) in enumerate(results, start=1):
    print(f"\nCustomer request {number}")
    print("HTTP Status:", status)
    print("Response:", data)
