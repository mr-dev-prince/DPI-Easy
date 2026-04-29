from collections import defaultdict

# Stores connection information
connections = defaultdict(lambda: {
    "packets": 0,
    "bytes": 0,
    "protocol": ""
})


def track_connection(packet, protocol, src_ip, dst_ip, src_port, dst_port):

    connection_key = (
        src_ip,
        src_port,
        dst_ip,
        dst_port
    )

    connection = connections[connection_key]

    # Update stats
    connection["packets"] += 1
    connection["bytes"] += len(packet)
    connection["protocol"] = protocol

    # Print connection info
    print("\n===== CONNECTION TRACKER =====")
    print(f"Protocol : {protocol}")
    print(f"Connection : {src_ip}:{src_port} -> {dst_ip}:{dst_port}")
    print(f"Packets : {connection['packets']}")
    print(f"Bytes   : {connection['bytes']}")