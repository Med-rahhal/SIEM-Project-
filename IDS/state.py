from collections import defaultdict
import time

TIME_WINDOW = 10
ALERT_COOLDOWN = 15

syn_counter = defaultdict(int)
udp_counter = defaultdict(int)
icmp_counter = defaultdict(int)
port_counter = defaultdict(set)

last_alert = {}

last_reset = time.time()

def reset_counters():
    global last_reset
    if time.time() - last_reset > TIME_WINDOW:
        syn_counter.clear()
        udp_counter.clear()
        icmp_counter.clear()
        port_counter.clear()
        last_reset = time.time()

