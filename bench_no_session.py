# bench_no_session.py - New connection per request
# Each request creates a new TCP connection (incurs full handshake latency)

import requests
import time

URL = "http://10.10.0.2:8000/"
N = 100

print(f"Benchmarking {N} requests WITHOUT session (new connection each time)...")
print(f"Target: {URL}\n")

start = time.time()
for i in range(N):
    requests.get(URL)
    if (i + 1) % 20 == 0:
        print(f"  Completed {i + 1}/{N}")
end = time.time()

total = end - start
avg = total / N

print(f"\n{'='*50}")
print(f"No-session total: {total:.3f}s")
print(f"Avg per request:  {avg*1000:.1f}ms")
print(f"{'='*50}")

