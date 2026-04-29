from collections import defaultdict

# Global statistics
stats = {
    "total_packets": 0,
    "tcp_packets": 0,
    "udp_packets": 0,
    "total_bytes": 0,
    "blocked_events": 0
}

# Traffic distribution
top_source_ips = defaultdict(int)
top_destination_ips = defaultdict(int)


def update_stats(
    protocol,
    src_ip,
    dst_ip,
    packet_size
):

    # Global counters
    stats["total_packets"] += 1
    stats["total_bytes"] += packet_size

    # Protocol counters
    if protocol == "TCP":
        stats["tcp_packets"] += 1

    elif protocol == "UDP":
        stats["udp_packets"] += 1

    # IP counters
    top_source_ips[src_ip] += 1
    top_destination_ips[dst_ip] += 1


def increment_blocked_events():

    stats["blocked_events"] += 1


def print_stats():

    print("\n========== TRAFFIC STATS ==========")

    print(f"Total Packets : {stats['total_packets']}")
    print(f"TCP Packets   : {stats['tcp_packets']}")
    print(f"UDP Packets   : {stats['udp_packets']}")
    print(f"Total Bytes   : {stats['total_bytes']}")
    print(f"Blocked Events: {stats['blocked_events']}")

    print("\nTop Source IPs:")

    sorted_sources = sorted(
        top_source_ips.items(),
        key=lambda x: x[1],
        reverse=True
    )[:5]

    for ip, count in sorted_sources:
        print(f"{ip} -> {count}")

    print("\nTop Destination IPs:")

    sorted_destinations = sorted(
        top_destination_ips.items(),
        key=lambda x: x[1],
        reverse=True
    )[:5]

    for ip, count in sorted_destinations:
        print(f"{ip} -> {count}")