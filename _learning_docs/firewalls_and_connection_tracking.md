# Connection Tracking Engine

## Overview

This module tracks active TCP and UDP sessions in real time.

Each connection is identified using:

```text
(src_ip, src_port, dst_ip, dst_port)
```

The tracker maintains:
- Packet count
- Total transferred bytes
- Protocol type
- Session flow information

---

## Example Output

```text
===== CONNECTION TRACKER =====
Protocol : TCP
Connection : 192.168.0.106:49614 -> 20.189.173.3:443
Packets : 18
Bytes   : 16684
```

---

## TCP Flags Observed

| Flag | Meaning |
|---|---|
| A | ACK (Acknowledgement) |
| PA | PUSH + ACK (Data Transfer + Acknowledgement) |

---

# What is a Firewall?

A firewall is a network security system that monitors and controls incoming and outgoing traffic based on predefined rules.

It helps:
- Block malicious traffic
- Restrict unauthorized access
- Monitor network activity
- Enforce security policies

---

# Types of Firewalls

| Firewall Type | Description |
|---|---|
| Packet Filtering Firewall | Inspects packets individually using IPs, ports, and protocols |
| Stateful Firewall | Tracks active connections and session states |
| Proxy Firewall | Acts as an intermediary between client and server |
| Next-Generation Firewall (NGFW) | Includes DPI, intrusion detection, application awareness, etc. |

---

# Why Connection Tracking Matters

Connection tracking is the foundation of:
- Stateful Firewalls
- NAT Routers
- Intrusion Detection Systems (IDS)
- Deep Packet Inspection (DPI)
- Traffic Monitoring Systems

Instead of treating packets independently, the system understands complete network sessions.

---

## Run

```bash
sudo python3 main.py
```