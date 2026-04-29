# Deep Packet Inspection (DPI) System [ EASY ]

A multi-threaded Deep Packet Inspection (DPI) and traffic monitoring system built using Python.

This project demonstrates:
- Packet Sniffing
- TCP/UDP Analysis
- DNS Inspection
- HTTP Payload Inspection
- Stateful Connection Tracking
- Multi-Threaded Packet Processing
- Load Balancing
- Traffic Telemetry
- Monitoring APIs using FastAPI

---

# Features

## Packet Sniffing
Capture live network packets using Scapy.

Supports:
- TCP
- UDP
- DNS
- HTTP

---

## TCP / UDP Analysis

Extract:
- Source/Destination IPs
- Ports
- TCP Flags
- Payload Sizes

Learned concepts:
- TCP Handshake
- ACK / SYN / FIN flags
- Connection-oriented vs connectionless protocols

---

## DNS Inspection

Detect and inspect:
- Requested domains
- DNS query types
- DNS query classes

Example:

```text
Requested Domain : youtube.com
Query Type       : 1
```

---

## HTTP Payload Inspection

Inspect plaintext HTTP traffic:
- HTTP Methods
- Host Headers
- User-Agent
- URLs
- Keywords

Example:

```http
GET / HTTP/1.1
Host: localhost:8080
```

---

## Stateful Connection Tracking

Track active sessions using:

```text
(src_ip, src_port, dst_ip, dst_port)
```

Maintains:
- Packet Counts
- Total Bytes
- Protocol Information

---

## Multi-Threaded Processing

Implemented:
- Producer-Consumer Architecture
- Thread-Safe Queues
- Worker Thread Pools

Architecture:

```text
Packet Capture
      ↓
Queue
      ↓
Worker Threads
      ↓
Packet Processing
```

---

## Load Balancing

Implemented:
- Round Robin Distribution
- Flow Affinity Hashing
- Multi-Queue Worker Architecture

Ensures:
- Better scalability
- Session consistency
- Parallel packet processing

---

## Traffic Telemetry

Collects:
- Total Packets
- TCP/UDP Counts
- Total Bandwidth
- Top Source IPs
- Top Destination IPs
- Blocked Events

---

## Monitoring APIs

Built using FastAPI.

Endpoints:

| Endpoint | Description |
|---|---|
| `/health` | API health status |
| `/stats` | Traffic statistics |
| `/connections` | Active tracked connections |

Swagger Dashboard:

```text
http://127.0.0.1:8000/docs
```

---

# Project Architecture

```text
Packet Capture
      ↓
Load Balancer
      ↓
Worker Queues
      ↓
Worker Threads
      ↓
Packet Parsing
      ↓
DPI Inspection
      ↓
Policy Engine
      ↓
Telemetry Aggregation
      ↓
FastAPI Monitoring API
```

---

# Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core Language |
| Scapy | Packet Sniffing & Parsing |
| FastAPI | Monitoring APIs |
| Uvicorn | ASGI Server |
| Threading | Concurrent Processing |
| Queue | Thread-Safe Queues |

---

# Project Structure

```text
dpi-project/
│
├── capture/
│   ├── sniffer.py
│   └── parser.py
│
├── dpi/
│   ├── dns_inspector.py
│   ├── http_inspector.py
│   ├── policy_engine.py
│   ├── rules.py
│   ├── connection_tracker.py
│   └── stats_engine.py
│
├── workers/
│   ├── worker.py
│   ├── load_balancer.py
│   ├── packet_queue.py
│   └── stats_monitor.py
│
├── dashboard/
│   └── api.py
│
├── main.py
└── requirements.txt
```

---

# Installation

## Clone Project

```bash
git clone <repository-url>
cd dpi-project
```

---

## Install Dependencies

```bash
pip install scapy fastapi uvicorn
```

---

# Run Project

```bash
sudo python3 main.py
```

---

# Open Monitoring Dashboard

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

---

# Example Output

## DNS Inspection

```text
========== DNS QUERY ==========
Requested Domain : google.com
Query Type       : 1
```

---

## HTTP Inspection

```text
========== HTTP REQUEST ==========
Request : GET / HTTP/1.1
Host: 192.168.0.100:8080
```

---

## Traffic Statistics

```text
========== TRAFFIC STATS ==========
Total Packets : 740
TCP Packets   : 79
UDP Packets   : 661
Total Bytes   : 428336
Blocked Events: 0
```

---

# Concepts Covered

- TCP/IP
- UDP
- DNS
- HTTP
- Deep Packet Inspection (DPI)
- Stateful Networking
- Firewall Concepts
- Traffic Analysis
- Multi-Threading
- Queues
- Load Balancing
- Flow Hashing
- Telemetry
- Observability APIs

---

# Limitations

This project is educational and does NOT implement:
- Kernel-level packet blocking
- TLS decryption
- Zero-copy networking
- Full TCP stream reassembly
- Production-grade DPI optimization

Modern HTTPS traffic is encrypted, so payload inspection is limited.

---

# Possible Improvements

| Feature | Difficulty |
|---|---|
| TLS SNI Inspection | Medium |
| WebSocket Telemetry | Medium |
| Packet Replay Engine | Medium |
| PCAP Export | Easy |
| GeoIP Tracking | Easy |
| Regex-Based Detection | Medium |
| Intrusion Detection Rules | Medium |
| Real Packet Blocking | Hard |
| Linux NFQUEUE Integration | Advanced |
| Protocol Fingerprinting | Advanced |

---

# Learning Outcomes

This project provides hands-on experience with:
- Network Protocols
- Traffic Monitoring
- DPI Fundamentals
- Concurrent Systems
- Backend Observability
- Security Engineering
- Stateful Packet Analysis

---

# Disclaimer

This project is intended for:
- educational purposes
- learning networking concepts
- cybersecurity experimentation
- traffic analysis practice

Use responsibly and only on networks you own or are authorized to monitor.