#!/usr/bin/env python3
# bench_both_tls.py - Benchmark with HTTPS to show TLS handshake cost

import requests
import time
import urllib3

# Suppress InsecureRequestWarning for self-signed cert
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

URL = "https://10.10.0.2:8443/"
N = 100


def bench_no_session():
    """New connection per request - full TCP + TLS handshake each time"""
    start = time.time()
    for _ in range(N):
        requests.get(URL, verify=False)
    return time.time() - start


def bench_session():
    """Persistent connection - single TCP + TLS handshake, reused"""
    session = requests.Session()
    start = time.time()
    for _ in range(N):
        session.get(URL, verify=False)
    return time.time() - start


if __name__ == "__main__":
    print(f"Benchmarking {N} HTTPS requests each...")
    print(f"Target: {URL}")
    print("(TLS adds 1-2 RTTs per new connection)\n")

    # Verify connectivity
    try:
        requests.get(URL, verify=False, timeout=5)
    except requests.exceptions.ConnectionError:
        print("ERROR: Cannot connect to server at", URL)
        print("Make sure the TLS server is running:")
        print("  sudo ip netns exec latencytest python3 server_tls.py")
        exit(1)

    print("Running session benchmark...")
    session_time = bench_session()
    session_avg = session_time / N

    print("Running no-session benchmark...")
    no_session_time = bench_no_session()
    no_session_avg = no_session_time / N

    speedup = no_session_time / session_time

    print(f"\n{'='*60}")
    print(f"RESULTS - HTTPS ({N} requests each)")
    print(f"{'='*60}")
    print(f"{'Method':<20} {'Total':>12} {'Avg/req':>12}")
    print(f"{'-'*60}")
    print(f"{'No Session':<20} {no_session_time:>10.3f}s {no_session_avg*1000:>10.1f}ms")
    print(f"{'Session':<20} {session_time:>10.3f}s {session_avg*1000:>10.1f}ms")
    print(f"{'-'*60}")
    print(f"Session is {speedup:.2f}x faster")
    print(f"Time saved per request: {(no_session_avg - session_avg)*1000:.1f}ms")
    print(f"{'='*60}")
    print()
    print("Breakdown (with 100ms latency):")
    print("  No Session: TCP handshake (100ms) + TLS handshake (~200ms) + request (100ms)")
    print("  Session:    Connection reused, only request RTT (100ms)")

