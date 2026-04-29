# DNS Packet Inspection

## Overview

This module captures and analyzes DNS packets using Python and Scapy.

It extracts:
- Requested domain name
- DNS query type
- Query class
- Source and destination IPs
- DNS transport information

---

## Example Output

```text
========== DNS QUERY ==========
Requested Domain : devprince.xyz.
Query Type       : 1
Query Class      : 1
```

---

## Packet Details

| Field | Meaning |
|---|---|
| Requested Domain | Domain being resolved |
| Query Type 1 | A Record request (IPv4 address lookup) |
| Query Class 1 | IN (Internet class) |
| UDP Port 53 | Standard DNS communication port |

---

## Common DNS Query Types

| Type | Meaning |
|---|---|
| 1 | A Record (IPv4 Address) |
| 28 | AAAA Record (IPv6 Address) |
| 5 | CNAME (Canonical Name / Alias) |
| 15 | MX Record (Mail Server) |
| 2 | NS Record (Name Server) |
| 16 | TXT Record |

---

## Common DNS Query Classes

| Class | Meaning |
|---|---|
| 1 | IN (Internet) |
| 3 | CH (Chaos) |
| 4 | HS (Hesiod) |

> Most internet DNS traffic uses Class 1 (IN).

---

## Run

```bash
sudo python3 main.py
```