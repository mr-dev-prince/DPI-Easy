from threading import Thread
import uvicorn

from capture.sniffer import start_sniffing
from workers.worker import start_worker_threads
from workers.stats_monitor import start_stats_monitor


def start_api():

    uvicorn.run(
        "dashboard.api:app",
        host="0.0.0.0",
        port=8000,
        reload=False
    )


if __name__ == "__main__":

    # Start worker pool
    start_worker_threads()

    # Start telemetry monitor
    stats_thread = Thread(
        target=start_stats_monitor,
        daemon=True
    )

    stats_thread.start()

    # Start FastAPI server
    api_thread = Thread(
        target=start_api,
        daemon=True
    )

    api_thread.start()

    # Start packet capture
    start_sniffing()