from scapy.layers.inet import IP, TCP, UDP, ICMP
from collections import defaultdict
import time

TIME_WINDOW = 10
THRESHOLD = 50

syn_counter = defaultdict(int)
udp_counter = defaultdict(int)
icmp_counter = defaultdict(int)
port_counter = defaultdict(set)

last_reset = time.time()

def reset_counters():
    global last_reset
    if time.time() - last_reset > TIME_WINDOW:
        syn_counter.clear()
        udp_counter.clear()
        icmp_counter.clear()
        port_counter.clear()
        last_reset = time.time()

#  SYN Flood
def detect_syn_flood(pkt):
    reset_counters()
    if IP in pkt and TCP in pkt and pkt[TCP].flags == "S":
        src = pkt[IP].src
        syn_counter[src] += 1
        if syn_counter[src] > THRESHOLD:
            return True, {
                "attack_type": "SYN Flood",
                "severity": "HIGH",
                "confidence": 0.85,
                "protocol": "TCP"
            }, pkt
    return False, None, None

#  UDP Flood
def detect_udp_flood(pkt):
    reset_counters()
    if IP in pkt and UDP in pkt:
        src = pkt[IP].src
        udp_counter[src] += 1
        if udp_counter[src] > THRESHOLD:
            return True, {
                "attack_type": "UDP Flood",
                "severity": "HIGH",
                "confidence": 0.80,
                "protocol": "UDP"
            }, pkt
    return False, None, None

#  ICMP Flood
def detect_icmp_flood(pkt):
    reset_counters()
    if IP in pkt and ICMP in pkt:
        src = pkt[IP].src
        icmp_counter[src] += 1
        if icmp_counter[src] > THRESHOLD:
            return True, {
                "attack_type": "ICMP Flood",
                "severity": "MEDIUM",
                "confidence": 0.75,
                "protocol": "ICMP"
            }, pkt
    return False, None, None

# Port Scan
def detect_port_scan(pkt):
    reset_counters()
    if IP in pkt and TCP in pkt:
        src = pkt[IP].src
        port_counter[src].add(pkt[TCP].dport)
        if len(port_counter[src]) > 20:
            return True, {
                "attack_type": "Port Scan",
                "severity": "MEDIUM",
                "confidence": 0.70,
                "protocol": "TCP"
            }, pkt
    return False, None, None

RULES = [
    detect_port_scan,   # priorité haute
    detect_syn_flood,
    detect_udp_flood,
    detect_icmp_flood
]


