
# Customer Churn Prediction - API Benchmark

## Test Configuration
- API: FastAPI
- Endpoint: POST /predict
- Total requests: 100
- Warm-up requests: 5
- Test type: Sequential local requests

## Results

| Metric | Result |
|---|---:|
| Total requests | 100 |
| Successful requests | 100 |
| Failed requests | 0 |
| Average latency | 22.10 ms |
| P50 latency | 16.99 ms |
| P95 latency | 40.96 ms |
| P99 latency | 47.71 ms |
| Throughput | 45.24 requests/sec |
| Total time | 2.21 seconds |

## Observations
- All 100 API requests completed successfully.
- No request failures were recorded.
- Average response latency was 22.10 ms.
- P95 response latency was 40.96 ms.
- Measured throughput was 45.24 requests per second.

## Limitation
This was a sequential local benchmark using a repeated
sample customer. Concurrent production load testing
has not yet been performed.
