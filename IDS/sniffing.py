from scapy.all import sniff, IP
from rules import RULES
from alerts import handle_alert
from prevention.block import is_blocked

def analyze_packet(pkt):
    if not pkt.haslayer(IP):
        return

    src_ip = pkt[IP].src
                         
    if is_blocked(src_ip):
        return


    for rule in RULES:
        try:
            detected, alert_data, packet = rule(pkt)
            if detected:
        
                handle_alert(alert_data, packet)
        except Exception as e:
            print(f"[ERREUR RULE] {e}")

def start_sniffing():
    sniff(
        iface="ens224",   
        filter="ip",
        prn=analyze_packet,
        store=False
    )

