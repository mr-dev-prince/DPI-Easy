# Deep Packet Inspection (DPI) Project — Learning Summary

# Project Overview

This project demonstrates the fundamentals of:
- Packet Sniffing
- Deep Packet Inspection (DPI)
- Stateful Traffic Analysis
- Multi-Threaded Packet Processing
- Load Balancing
- Traffic Telemetry
- Monitoring APIs

Built using:
- Python
- Scapy
- FastAPI
- Threading
- Queue-based Processing

---

# System Architecture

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

# Concepts Learned

## Networking Fundamentals

- IP Addressing
- MAC Addresses
- Ports
- TCP vs UDP
- DNS Resolution
- HTTP/HTTPS
- Packet Structure
- Encapsulation

---

## TCP Concepts

- TCP Handshake
- SYN / ACK / FIN Flags
- Reliable Communication
- Session-Based Communication
- Flow Control
- Stateful Connections

### TCP Handshake

```text
Client -> SYN
Server -> SYN ACK
Client -> ACK
```

---

## UDP Concepts

- Connectionless Communication
- Faster but Unreliable Transport
- Lightweight Protocol Design
- QUIC / HTTP3 Traffic

---

## DNS Inspection

Learned:
- DNS Query Parsing
- A Records
- DNS over UDP
- Domain Extraction

Example:

```text
youtube.com
google.com
github.com
```

DNS inspection is commonly used in:
- Firewalls
- ISP Filtering
- Content Blocking
- Enterprise Monitoring

---

## HTTP Inspection

Learned:
- HTTP Request Parsing
- Host Header Inspection
- User-Agent Analysis
- Payload Inspection
- Keyword Detection

Example:

```http
GET / HTTP/1.1
Host: example.com
```

---

## Deep Packet Inspection (DPI)

DPI means inspecting:
- Packet Headers
- Payload Content
- Protocol Metadata
- Traffic Behavior

Used in:
- Firewalls
- IDS/IPS Systems
- Traffic Monitoring
- Security Appliances

---

# Firewall Concepts Learned

## What is a Firewall?

A firewall is a security system that monitors and controls network traffic using predefined rules.

---

## Types of Firewalls

| Firewall Type | Description |
|---|---|
| Packet Filtering Firewall | Filters packets using IPs, ports, protocols |
| Stateful Firewall | Tracks active sessions and connections |
| Proxy Firewall | Intermediary between client and server |
| Next-Generation Firewall (NGFW) | DPI + IDS + Application Awareness |

---

# Stateful Connection Tracking

Tracked using:

```text
(src_ip, src_port, dst_ip, dst_port)
```

Learned:
- Session Tracking
- Stateful Networking
- Traffic Flow Analysis
- Connection Lifecycle

---

# Multi-Threading Concepts

Implemented:
- Producer-Consumer Architecture
- Thread-Safe Queues
- Worker Pools
- Concurrent Packet Processing

Architecture:

```text
Capture Thread
      ↓
Queue
      ↓
Worker Threads
```

---

# Load Balancing Concepts

Implemented:
- Round Robin Distribution
- Flow Affinity Hashing
- Multi-Queue Worker Design

---

## Flow Hashing

Used:

```text
(src_ip, src_port, dst_ip, dst_port)
```

to consistently route:
- same connection
- same worker

This improves:
- session consistency
- DPI accuracy
- scalability

---

# Traffic Telemetry

Built telemetry system tracking:
- Total Packets
- TCP/UDP Counts
- Bandwidth Usage
- Top Source IPs
- Top Destination IPs
- Blocked Events

---

# FastAPI Monitoring APIs

Created APIs:

| Endpoint | Purpose |
|---|---|
| `/health` | Service Health |
| `/stats` | Traffic Statistics |
| `/connections` | Active Sessions |

---

# Important Engineering Lessons

## Threads vs Processes

Learned:
- Threads share memory
- Processes do not share memory automatically

---

## Why HTTPS Makes DPI Hard

HTTPS encrypts:
- URLs
- Payloads
- Headers

Modern DPI systems rely more on:
- DNS
- TLS Metadata
- SNI
- Traffic Fingerprinting

---

## Why Queues Matter

Queues help:
- absorb traffic bursts
- prevent packet drops
- decouple capture from processing

---

## Why Flow Affinity Matters

Without flow affinity:
- packets of same connection may reach different workers
- session tracking becomes inconsistent

---

# Improvements That Can Be Added

| Feature | Difficulty |
|---|---|
| TLS SNI Inspection | Medium |
| WebSocket Live Telemetry | Medium |
| PCAP Export | Easy |
| Packet Replay Engine | Medium |
| GeoIP Tracking | Easy |
| Intrusion Detection Rules | Medium |
| Regex-Based Payload Inspection | Medium |
| Real Packet Blocking | Hard |
| Linux NFQUEUE Integration | Advanced |
| Protocol Fingerprinting | Advanced |
| DPDK Optimization | Very Advanced |

---

# Real-World Technologies Related to This Project

| Technology | Usage |
|---|---|
| Wireshark | Packet Analysis |
| Snort | Intrusion Detection |
| Suricata | DPI / IDS |
| PF / iptables | Firewalling |
| DPDK | High-Speed Packet Processing |
| Zeek | Network Security Monitoring |

---

# Common Interview Questions

## Networking Basics

### What is the difference between TCP and UDP?

TCP:
- reliable
- connection-oriented
- ordered delivery

UDP:
- faster
- connectionless
- no reliability guarantees

---

### What is DNS?

DNS translates:
```text
domain name -> IP address
```

---

### Why does DNS usually use UDP?

Because:
- lightweight
- low latency
- small request/response size

---

### What is a port?

A logical communication endpoint used by applications.

Example:
- 80 → HTTP
- 443 → HTTPS
- 53 → DNS

---

# DPI Questions

### What is Deep Packet Inspection?

Inspecting:
- packet headers
- payloads
- protocol metadata

to analyze traffic behavior.

---

### Why is HTTPS difficult for DPI systems?

Because payload data becomes encrypted.

Only metadata remains visible.

---

### What is Layer-7 inspection?

Inspection of:
- HTTP
- DNS
- application-layer protocols

instead of only IP/TCP headers.

---

# Firewall Questions

### Difference between stateless and stateful firewall?

| Stateless | Stateful |
|---|---|
| Packet-by-packet filtering | Tracks sessions |
| No connection awareness | Connection aware |
| Faster | Smarter |

---

### Why is connection tracking important?

It enables:
- session awareness
- secure filtering
- NAT handling
- flow validation

---

# Systems Design Questions

### Why use queues in packet processing?

Queues:
- decouple capture and processing
- prevent packet loss
- absorb traffic bursts

---

### Why use worker threads?

To process packets concurrently and improve throughput.

---

### What is load balancing?

Distributing workload across multiple workers or systems.

---

### Why use flow hashing?

To ensure packets from same connection always go to same worker.

---

### Difference between threads and processes?

| Threads | Processes |
|---|---|
| Shared memory | Separate memory |
| Lightweight | Heavier |
| Faster communication | IPC required |

---

# Security Questions

### Why is plaintext HTTP dangerous?

Because attackers can inspect:
- credentials
- cookies
- tokens
- requests

without encryption.

---

### How do ISPs block websites even with HTTPS?

Using:
- DNS filtering
- IP blocking
- TLS SNI inspection

---

# Final Outcome

This project demonstrates:
- networking fundamentals
- concurrent systems
- DPI basics
- stateful traffic analysis
- traffic telemetry
- backend observability

and provides a strong foundation for:
- cybersecurity
- backend systems
- network engineering
- traffic analysis
- security tooling