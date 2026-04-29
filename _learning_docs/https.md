## Traditional HTTPS v/s Moder HTTPS/3

- `HTTPS` (Hypertext Transfer Protocol Secure) is the traditional secure version of HTTP that uses TLS (Transport Layer Security) to encrypt data between the client and server. It typically runs over TCP port 443.

- `HTTP/3` is the latest version of the HTTP protocol that uses QUIC (Quick UDP Internet Connections) as its transport layer, which runs over UDP instead of TCP. HTTP/3 is designed to improve performance and reduce latency compared to traditional HTTPS.

- `Encryption` : Both HTTPS and HTTP/3 provide encryption to secure data in transit. However, HTTP/3 has built-in encryption using TLS 1.3, while traditional HTTPS relies on the TLS layer on top of TCP.

- `Performance` : HTTP/3 is designed to reduce latency and improve performance by eliminating the need for multiple round trips during connection establishment and by allowing multiplexing of multiple requests over a single connection. Traditional HTTPS can suffer from head-of-line blocking, where a single lost packet can delay all subsequent packets.

- `Compatibility` : Traditional HTTPS is widely supported by all browsers and servers, while HTTP/3 is still in the process of being adopted and may not be supported by all clients and servers yet.

