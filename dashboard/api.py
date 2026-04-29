from fastapi import FastAPI
from dpi.stats_engine import (
    stats,
    top_source_ips,
    top_destination_ips
)

from dpi.connection_tracker import connections

app = FastAPI()


@app.get("/")
def home():

    return {
        "message": "DPI Monitoring API Running"
    }


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


@app.get("/stats")
def get_stats():

    return {
        "stats": stats,
        "top_source_ips": dict(top_source_ips),
        "top_destination_ips": dict(top_destination_ips)
    }


@app.get("/connections")
def get_connections():

    formatted_connections = []

    for key, value in connections.items():

        formatted_connections.append({
            "connection": str(key),
            "data": value
        })

    return {
        "active_connections": formatted_connections
    }