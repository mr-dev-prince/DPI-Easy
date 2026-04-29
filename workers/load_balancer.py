from queue import Queue

# Number of worker queues
WORKER_COUNT = 4

# Create separate queue for each worker
worker_queues = [
    Queue(maxsize=5000)
    for _ in range(WORKER_COUNT)
]

# Round-robin counter
current_queue = 0


def distribute_packet(packet):

    global current_queue

    try:
        # Push packet to selected queue
        worker_queues[current_queue].put_nowait(packet)

        # Move to next queue
        current_queue = (
            current_queue + 1
        ) % WORKER_COUNT

    except Exception:

        print("[!] Worker Queue Full")