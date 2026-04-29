from scapy.all import DNSQR
from dpi.rules import is_blocked_domain


def inspect_dns(packet):

    if packet.haslayer(DNSQR):

        query = packet[DNSQR]

        domain_name = query.qname.decode()

        cleaned_domain = domain_name.lower().strip(".")

        print("\n========== DNS QUERY ==========")
        print(f"Requested Domain : {cleaned_domain}")

        # Rule engine check
        if is_blocked_domain(cleaned_domain):

            print("[!] BLOCKED DOMAIN DETECTED")
        else:
            print("[+] Allowed Domain")
            