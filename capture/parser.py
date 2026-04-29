from scapy.all import IP, TCP, UDP, Raw
from dpi.dns_inspector import inspect_dns
from dpi.connection_tracker import track_connection
from dpi.stats_engine import update_stats
from dpi.http_inspector import inspect_http

def parse_packet(packet):

    # Check if packet has IP layer
    if IP not in packet:
        return

    ip_layer = packet[IP]
    inspect_dns(packet)

    source_ip = ip_layer.src
    destination_ip = ip_layer.dst

    print("\n==============================")
    print(f"Source IP      : {source_ip}")
    print(f"Destination IP : {destination_ip}")

    # -----------------------------
    # TCP PACKETS
    # -----------------------------
    if TCP in packet:

        tcp_layer = packet[TCP]

        source_port = tcp_layer.sport
        destination_port = tcp_layer.dport
        flags = tcp_layer.flags

        print("[TCP PACKET]")
        print(f"Source Port      : {source_port}")
        print(f"Destination Port : {destination_port}")
        print(f"Flags            : {flags}")

        track_connection(
            packet=packet,
            protocol="TCP",
            src_ip=source_ip,
            dst_ip=destination_ip,
            src_port=source_port,
            dst_port=destination_port
        )

        inspect_http(packet)

        update_stats(
            protocol="TCP",
            src_ip=source_ip,
            dst_ip=destination_ip,
            packet_size=len(packet)
        )

        # Payload inspection
        if Raw in packet:
            payload = packet[Raw].load
            print(f"Payload Size     : {len(payload)} bytes")

    # -----------------------------
    # UDP PACKETS
    # -----------------------------
    elif UDP in packet:

        udp_layer = packet[UDP]

        source_port = udp_layer.sport
        destination_port = udp_layer.dport

        # print("[UDP PACKET]")
        # print(f"Source Port      : {source_port}")
        # print(f"Destination Port : {destination_port}")
        track_connection(
            packet=packet,
            protocol="UDP",
            src_ip=source_ip,
            dst_ip=destination_ip,
            src_port=source_port,
            dst_port=destination_port
        )

        update_stats(
            protocol="UDP",
            src_ip=source_ip,
            dst_ip=destination_ip,
            packet_size=len(packet)
        )

        if Raw in packet:
            payload = packet[Raw].load
            print(f"Payload Size     : {len(payload)} bytes")