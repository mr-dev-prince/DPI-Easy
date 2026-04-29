# Load Balancing Packet Processing

## Overview

This module introduces packet load balancing using:
- Multiple worker queues
- Worker thread distribution
- Round-robin scheduling

Instead of sending all packets to a single shared queue, packets are distributed across multiple worker queues for better scalability and parallel processing.

---

# Architecture

```text
Packet Capture Thread
          ↓
      Load Balancer
          ↓
 ┌────────┼────────┐
 ↓        ↓        ↓
Queue 1  Queue 2  Queue 3 ...
 ↓        ↓        ↓
Worker 1 Worker 2 Worker 3
```

---

# Load Balancing Strategy

## Round Robin

Packets are distributed sequentially:

```text
Packet 1 → Worker 1
Packet 2 → Worker 2
Packet 3 → Worker 3
Packet 4 → Worker 4
Packet 5 → Worker 1
```

This evenly distributes traffic across workers.

---

# Why Multiple Queues Matter

Using a single queue can create:
- Thread contention
- Queue bottlenecks
- Reduced throughput

Dedicated queues improve:
- Parallelism
- Scalability
- Worker independence

---

# Real-World Usage

This architecture is commonly used in:
- Load Balancers
- Deep Packet Inspection (DPI) Systems
- Intrusion Detection Systems (IDS)
- Streaming Pipelines
- High-Performance Networking Systems

---

# Run

```bash
sudo python3 main.py
```