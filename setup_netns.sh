#!/bin/bash
# setup_netns.sh - Create network namespace with latency injection
# Run with: sudo ./setup_netns.sh

set -e

NETNS="latencytest"
VETH_HOST="veth-host"
VETH_NS="veth-ns"
HOST_IP="10.10.0.1/24"
NS_IP="10.10.0.2/24"
LATENCY_MS="${1:-100}"  # Default 100ms, or pass as argument

echo "Setting up network namespace for latency testing..."

# Clean up any existing setup
ip netns del $NETNS 2>/dev/null || true
ip link del $VETH_HOST 2>/dev/null || true

# 1. Create network namespace
echo "Creating namespace: $NETNS"
ip netns add $NETNS

# 2. Create veth pair
echo "Creating veth pair: $VETH_HOST <-> $VETH_NS"
ip link add $VETH_HOST type veth peer name $VETH_NS
ip link set $VETH_NS netns $NETNS

# 3. Configure host side
echo "Configuring host interface: $HOST_IP"
ip addr add $HOST_IP dev $VETH_HOST
ip link set $VETH_HOST up

# 4. Configure namespace side
echo "Configuring namespace interface: $NS_IP"
ip netns exec $NETNS ip addr add $NS_IP dev $VETH_NS
ip netns exec $NETNS ip link set $VETH_NS up
ip netns exec $NETNS ip link set lo up

# 5. Apply latency
echo "Applying ${LATENCY_MS}ms latency to namespace interface"
ip netns exec $NETNS tc qdisc add dev $VETH_NS root netem delay ${LATENCY_MS}ms

echo ""
echo "=========================================="
echo "Setup complete!"
echo "=========================================="
echo ""
echo "Network namespace: $NETNS"
echo "Host IP:           10.10.0.1"
echo "Namespace IP:      10.10.0.2"
echo "Latency:           ${LATENCY_MS}ms"
echo ""
echo "To start the server:"
echo "  sudo ip netns exec $NETNS python3 server.py"
echo ""
echo "To verify latency:"
echo "  ping -c 3 10.10.0.2"
echo ""
echo "To clean up:"
echo "  sudo ./cleanup_netns.sh"
echo ""

