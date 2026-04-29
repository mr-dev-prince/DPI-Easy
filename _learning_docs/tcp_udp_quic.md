## `QUIC (Quick UDP Internet Connections)`

- The QUIC (Quick UDP Internet Connections) protocol is a modern transport layer network protocol designed by Google to make the web faster and more secure by replacing the traditional TCP+TLS stack.

- `UDP-Based`: Unlike traditional web traffic that uses TCP, QUIC runs on top of UDP, allowing it to handle packet loss and connection establishment much more flexibly in user space.

`Reduced Latency (0-RTT)`: QUIC combines the transport and cryptographic handshakes into one, allowing a client to start sending data immediately if it has connected to the server before.

`Elimination of Head-of-Line Blocking`: In TCP, if one packet is lost, all subsequent packets must wait; QUIC supports multiplexing without blocking, so a lost packet only affects its own specific data stream.

`Connection Migration`: QUIC identifies connections using a unique Connection ID rather than an IP address, meaning your download won't drop when your phone switches from Wi-Fi to cellular data.

`Built-in Encryption`: Unlike TCP, which requires an additional TLS layer, QUIC has TLS 1.3 encryption integrated directly into the protocol, ensuring all metadata (except the header) is secure by default.

### Why QUIC Exists ?

- TCP has problems:
    * handshake overhead
    * head-of-line blocking
    * latency

QUIC tries to fix this.

## TCP ( Transmission Control Protocol )

- TCP (Transmission Control Protocol) is a connection-oriented protocol that provides reliable, ordered, and error-checked delivery of data between applications running on hosts communicating over an IP network.

- `Connection-Oriented`: TCP establishes a connection between the sender and receiver before data can be sent, ensuring that both parties are ready for communication.

- `Reliable Delivery`: TCP guarantees that data sent from the sender will be delivered to the receiver without errors and in the correct order. If any data is lost or corrupted during transmission, TCP will retransmit it.

- `Flow Control`: TCP uses flow control mechanisms to prevent the sender from overwhelming the receiver with too much data at once.

## UDP ( User Datagram Protocol )

- UDP (User Datagram Protocol) is a connectionless protocol that allows applications to send messages (datagrams) without establishing a connection, providing a faster but less reliable communication method compared to TCP.

- `Connectionless`: UDP does not establish a connection before sending data, allowing for faster communication but without guarantees of delivery or order.

- `Unreliable Delivery`: UDP does not guarantee that messages will be delivered, nor does it ensure that they will arrive in the correct order. If a message is lost or corrupted, it will not be retransmitted.

- `Low Overhead`: UDP has a smaller header size compared to TCP, making it more efficient for applications that require fast transmission and can tolerate some loss of data, such as streaming media or online gaming.

## Use Cases

- `QUIC` is ideal for web applications that require low latency and secure connections, such as video streaming, online gaming, and real-time communication.

- `TCP` is suitable for applications that require reliable data transfer, such as web browsing, email, and file transfers.

- `UDP` is best for applications that prioritize speed over reliability, such as live video streaming, online gaming, and voice over IP (VoIP).