## `MTU - ( Maximum Transmission Unit )`

- MTU (Maximum Transmission Unit) is the largest size of a packet that can be transmitted over a network medium without fragmentation. It is typically measured in bytes and varies depending on the type of network.

- `Ethernet MTU` : The standard MTU for Ethernet networks is 1500 bytes, which means that any packet larger than this size will be fragmented into smaller packets for transmission.

- `Path MTU` : The Path MTU is the smallest MTU along the path from the source to the destination. If a packet exceeds the Path MTU, it will be fragmented or dropped, depending on the protocol used.

- `Fragmentation` : When a packet exceeds the MTU, it is divided into smaller fragments that can be transmitted over the network. Each fragment is sent as a separate packet and reassembled at the destination.

- `MTU Discovery` : MTU discovery is a technique used to determine the optimal MTU for a network path. It involves sending packets of increasing size until a packet is dropped, indicating that it exceeds the MTU.

- `Jumbo Frames` : Jumbo frames are Ethernet frames that have an MTU larger than the standard 1500 bytes, typically up to 9000 bytes. They can improve performance in certain network environments by reducing the overhead of processing multiple smaller packets.

