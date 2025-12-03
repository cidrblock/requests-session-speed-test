# Request Session Latency Benchmark

Demonstrates the performance difference between `requests.get()` (new connection per request) and `requests.Session()` (persistent connection) under simulated network latency.

Uses Linux network namespaces to inject latency without affecting system traffic.

## Quick Start

```bash
# 1. Setup namespace with 100ms latency (requires root)
sudo ./setup_netns.sh

# 2. Start server in the namespace (in a separate terminal)
sudo ip netns exec latencytest python3 server.py      # HTTP
sudo ip netns exec latencytest python3 server_tls.py  # HTTPS

# 3. Run benchmark from host
python3 bench_both.py      # HTTP
python3 bench_both_tls.py  # HTTPS

# 4. Cleanup when done
sudo ./cleanup_netns.sh
```

## Results (100ms latency)

### HTTP

```
Method                      Total      Avg/req
------------------------------------------------------------
No Session               30.330s      303.3ms
Session                  24.376s      243.8ms
------------------------------------------------------------
Session is 1.24x faster
Time saved per request: 59.5ms
```

### HTTPS (with TLS handshake overhead)

```
Method                      Total      Avg/req
------------------------------------------------------------
No Session               48.306s      483.1ms
Session                  24.627s      246.3ms
------------------------------------------------------------
Session is 1.96x faster
Time saved per request: 236.8ms
```

### Why the difference?

| Protocol | No Session | Session | Savings |
|----------|------------|---------|---------|
| HTTP     | TCP (100ms) + request (100ms) = ~200ms | request only (~100ms) | ~100ms |
| HTTPS    | TCP (100ms) + TLS (~200ms) + request (100ms) = ~400ms | request only (~100ms) | ~300ms |

With TLS, `Session` is nearly **2x faster** because it avoids repeating the expensive TLS handshake (2 RTTs).

## Files

- `setup_netns.sh` - Creates network namespace with latency
- `cleanup_netns.sh` - Removes namespace
- `server.py` - HTTP server (runs in namespace)
- `server_tls.py` - HTTPS server (runs in namespace)
- `bench_both.py` - HTTP benchmark
- `bench_both_tls.py` - HTTPS benchmark
- `bench_no_session.py` - Individual HTTP benchmark without session
- `bench_session.py` - Individual HTTP benchmark with session

## Adjusting Latency

```bash
# Setup with 50ms latency
sudo ./setup_netns.sh 50

# Or modify latency on existing setup
sudo ip netns exec latencytest tc qdisc replace dev veth-ns root netem delay 200ms

# Remove latency
sudo ip netns exec latencytest tc qdisc del dev veth-ns root
```

## Verify Setup

```bash
# Should show ~100ms round trip
ping -c 3 10.10.0.2
```

## Requirements

- Linux with network namespace support
- Root access (for namespace/tc commands)
- Python 3 with `requests` library

