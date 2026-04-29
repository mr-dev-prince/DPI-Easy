# Multi-Threaded Packet Processing Pipeline

## Overview

This module introduces concurrent packet processing using:
- Threads
- Shared queues
- Producer-consumer architecture

Instead of processing packets directly during capture, packets are pushed into a queue and processed by worker threads independently.

---

# Architecture

```text
Packet Capture Thread
          ↓
      Packet Queue
          ↓
    Worker Threads
          ↓
    Packet Processing
```

---

# Components

| Component | Role |
|---|---|
| Packet Capture Thread | Captures live packets |
| Queue Buffer | Temporarily stores packets |
| Worker Threads | Process packets concurrently |
| Parser Engine | Inspects and analyzes packets |

---

# Key Concepts

## Producer-Consumer Pattern

- Producer → Captures packets
- Consumer → Processes packets

The queue acts as a buffer between them.

---

## Thread-Safe Queue

Python `queue.Queue()` is thread-safe.

This allows multiple worker threads to safely process packets concurrently without manual locking.

---

## Daemon Threads

Worker threads run continuously in the background using:

```python
daemon=True
```

They automatically stop when the main program exits.

---

# Why Multi-Threading Matters

Without threading:

```text
Capture → Process
```

Packet processing can slow down packet capture.

With threading:

```text
Capture → Queue → Workers
```

capture remains fast while workers process packets independently.

---

# Real-World Usage

This architecture is used in:
- Deep Packet Inspection (DPI)
- Intrusion Detection Systems (IDS)
- Traffic Monitoring Systems
- SIEM Pipelines
- Network Security Appliances

---

# Run

```bash
sudo python3 main.py
```