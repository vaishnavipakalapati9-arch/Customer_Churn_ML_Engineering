
import json
import time
import math
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError

API_URL = "http://127.0.0.1:8000/predict"

payload = {
    "gender": "Female",
    "SeniorCitizen": 0,
    "Partner": "Yes",
    "Dependents": "No",
    "tenure": 12,
    "PhoneService": "Yes",
    "MultipleLines": "No",
    "InternetService": "DSL",
    "OnlineSecurity": "No",
    "OnlineBackup": "Yes",
    "DeviceProtection": "No",
    "TechSupport": "No",
    "StreamingTV": "No",
    "StreamingMovies": "No",
    "Contract": "Month-to-month",
    "PaperlessBilling": "Yes",
    "PaymentMethod": "Electronic check",
    "MonthlyCharges": 55.5,
    "TotalCharges": 666.0
}

def send_request():
    data = json.dumps(payload).encode("utf-8")

    request = Request(
        API_URL,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    with urlopen(request, timeout=10) as response:
        response.read()
        return response.status

# Warm-up requests (not included in benchmark)
for _ in range(5):
    send_request()

latencies = []
success_count = 0
error_count = 0

print("Starting 100 API requests...")

start_time = time.perf_counter()

for i in range(100):
    request_start = time.perf_counter()

    try:
        status = send_request()
        latency = (time.perf_counter() - request_start) * 1000

        if status == 200:
            success_count += 1
            latencies.append(latency)
        else:
            error_count += 1

    except (URLError, HTTPError, TimeoutError) as error:
        error_count += 1
        print(f"Request {i + 1} failed: {error}")

total_time = time.perf_counter() - start_time

def percentile(values, p):
    ordered = sorted(values)
    index = max(0, math.ceil(p * len(ordered)) - 1)
    return ordered[index]

print("\nAPI PERFORMANCE BENCHMARK")
print("-------------------------")
print("Total requests:", 100)
print("Successful requests:", success_count)
print("Failed requests:", error_count)

if latencies:
    print("Average latency (ms):", round(sum(latencies) / len(latencies), 2))
    print("P50 latency (ms):", round(percentile(latencies, 0.50), 2))
    print("P95 latency (ms):", round(percentile(latencies, 0.95), 2))
    print("P99 latency (ms):", round(percentile(latencies, 0.99), 2))
    print("Throughput (requests/sec):",
          round(success_count / total_time, 2))

print("Total benchmark time (sec):", round(total_time, 2))
