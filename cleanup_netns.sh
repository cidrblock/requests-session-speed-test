#!/bin/bash
# cleanup_netns.sh - Remove network namespace and veth pair
# Run with: sudo ./cleanup_netns.sh

set -e

NETNS="latencytest"
VETH_HOST="veth-host"

echo "Cleaning up network namespace setup..."

# Delete namespace (this also removes veth-ns inside it)
if ip netns list | grep -q "^$NETNS"; then
    echo "Deleting namespace: $NETNS"
    ip netns del $NETNS
else
    echo "Namespace $NETNS not found (already deleted?)"
fi

# Delete host-side veth
if ip link show $VETH_HOST &>/dev/null; then
    echo "Deleting veth: $VETH_HOST"
    ip link del $VETH_HOST
else
    echo "Veth $VETH_HOST not found (already deleted?)"
fi

echo "Cleanup complete!"

