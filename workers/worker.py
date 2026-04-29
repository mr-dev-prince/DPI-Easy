from threading import Thread
from capture.parser import parse_packet
from workers.load_balancer import worker_queues

def packet_worker(worker_id):

    queue = worker_queues[worker_id]

    while True:

        packet = queue.get()

        try:
            parse_packet(packet)

        except Exception as error:
            print(f"[WORKER ERROR] {error}")

        finally:
            queue.task_done()


def start_worker_threads():

    for worker_id in range(len(worker_queues)):

        thread = Thread(
            target=packet_worker,
            args=(worker_id,),
            daemon=True
        )

        thread.start()

        print(f"[+] Worker {worker_id} Started")