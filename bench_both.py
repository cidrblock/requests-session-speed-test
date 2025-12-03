#!/usr/bin/env python3
# bench_both.py - Run both benchmarks and compare results

import requests
import time

URL = "http://10.10.0.2:8000/"
N = 100

def bench_no_session():
    """New connection per request"""
    start = time.time()
    for _ in range(N):
        requests.get(URL)
    return time.time() - start

def bench_session():
    """Persistent connection via Session"""
    session = requests.Session()
    start = time.time()
    for _ in range(N):
        session.get(URL)
    return time.time() - start

if __name__ == "__main__":
    print(f"Benchmarking {N} requests each...")
    print(f"Target: {URL}\n")

    # Warm up / verify connectivity
    try:
        requests.get(URL, timeout=5)
    except requests.exceptions.ConnectionError:
        print("ERROR: Cannot connect to server at", URL)
        print("Make sure the server is running in the namespace:")
        print("  sudo ip netns exec latencytest python3 server.py")
        exit(1)

    print("Running session benchmark...")
    session_time = bench_session()
    session_avg = session_time / N

    print("Running no-session benchmark...")
    no_session_time = bench_no_session()
    no_session_avg = no_session_time / N

    speedup = no_session_time / session_time

    print(f"\n{'='*60}")
    print(f"RESULTS ({N} requests each)")
    print(f"{'='*60}")
    print(f"{'Method':<20} {'Total':>12} {'Avg/req':>12}")
    print(f"{'-'*60}")
    print(f"{'No Session':<20} {no_session_time:>10.3f}s {no_session_avg*1000:>10.1f}ms")
    print(f"{'Session':<20} {session_time:>10.3f}s {session_avg*1000:>10.1f}ms")
    print(f"{'-'*60}")
    print(f"Session is {speedup:.2f}x faster")
    print(f"Time saved per request: {(no_session_avg - session_avg)*1000:.1f}ms")
    print(f"{'='*60}")

