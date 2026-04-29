import time
from dpi.stats_engine import print_stats


def start_stats_monitor():

    while True:

        time.sleep(10)

        print_stats()