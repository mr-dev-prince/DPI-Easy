from scapy.all import sniff
from workers.load_balancer import distribute_packet


def process_packet(packet):
    distribute_packet(packet)

def start_sniffing():

    print("[*] Starting packet capture...")

    sniff(
        prn=process_packet,
        store=False,
    )