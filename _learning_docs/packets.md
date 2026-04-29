`Ether / IP / TCP 5.78.100.21:https > 192.168.0.106:49305 PA / Raw` - Incoming packet [ Server to your Laptop ]


`Ether / IP / TCP 192.168.0.106:49305 > 5.78.100.21:https A` - Outgoing packet [ Your Laptop to Server ]

- `Ether` : Ethernet frame header, which contains source and destination MAC addresses, and the type of payload (in this case, IP).

- `IP` : Internet Protocol header, which contains source and destination IP addresses, and other information about the packet.

- `TCP` : Transmission Control Protocol header, which contains source and destination port numbers, sequence number, acknowledgment number, and flags (in this case, PA for Push and Acknowledgment).

- `5.78.100.21:https > 192.168.0.106:49305` : Means that the source IP address is 5.78.100.21 and the destination IP address is 192.168.0.106.
    - Source IP address : 5.78.100.21
    - Destination IP address : 192.168.0.106
    - Source port : https (port 443)
    - Destination port : 49305

- `A/PA` : [ TCP Flags - Tiny Control Bits ] 
    - `A` : Acknowledgment flag, which indicates that the sender has received the previous packet and is acknowledging it.
    - `P` : Push flag, which indicates that the sender is pushing data to the receiver and wants it to be processed immediately.
    - `PA` : Both flags are set, indicating that the sender is acknowledging the previous packet and pushing data to the receiver at the same time.

- `Raw` : The payload of the packet, which contains the actual data being transmitted. In this case, it is raw data that has not been processed or interpreted by any higher-level protocol.
    - This is:
        * website data
        * encrypted HTTPS content
        * API response
        * HTML
        * JSON
        * video chunks

    - But because it’s HTTPS: you see encrypted bytes.