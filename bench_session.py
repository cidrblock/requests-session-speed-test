# bench_session.py - Persistent connection via Session
# Reuses TCP connection (skips handshake after first request)

import requests
import time

URL = "http://10.10.0.2:8000/"
N = 100

print(f"Benchmarking {N} requests WITH session (persistent connection)...")
print(f"Target: {URL}\n")

session = requests.Session()

start = time.time()
for i in range(N):
    session.get(URL)
    if (i + 1) % 20 == 0:
        print(f"  Completed {i + 1}/{N}")
end = time.time()

total = end - start
avg = total / N

print(f"\n{'='*50}")
print(f"Session total:   {total:.3f}s")
print(f"Avg per request: {avg*1000:.1f}ms")
print(f"{'='*50}")

