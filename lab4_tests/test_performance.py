import requests
import time

BASE_URL = "http://127.0.0.1:8000"

def test_performance_tasks():
    start = time.time()

    for _ in range(50):
        requests.get(f"{BASE_URL}/tasks")

    end = time.time()

    assert (end - start) < 5