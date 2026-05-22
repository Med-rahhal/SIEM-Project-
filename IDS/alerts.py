import time
import json
from collections import defaultdict
from prevention.block import block_ip
from exporter.send_alert import send_alert

# Tracker pour chaque IP : {ip: dernier_timestamp_alerte}
alert_tracker = defaultdict(float)
TIME_WINDOW = 10  # secondes

def handle_alert(alert_data, pkt):
    source_ip = pkt[0][1].src
    destination_ip = pkt[0][1].dst
    destination_port = pkt.sport if hasattr(pkt, "sport") else None

    current_time = time.time()

    # Vérifie si on a déjà affiché une alerte pour cette IP dans la fenêtre
    if current_time - alert_tracker[source_ip] < TIME_WINDOW:
        # ignore les paquets suivants pendant la fenêtre
        return

    # Met à jour le timestamp de la dernière alerte
    alert_tracker[source_ip] = current_time

    # Crée l'alerte
    alert = {
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "source_ip": source_ip,
        "destination_ip": destination_ip,
        "destination_port": destination_port,
        "protocol": alert_data["protocol"],
        "attack_type": alert_data["attack_type"],
        "severity": alert_data["severity"],
        "confidence": alert_data["confidence"],
        "action": "BLOCKED",
        "description": f"{alert_data['attack_type']} détectée"
    }

    # Logs
    with open("logs/alerts.log", "a") as f:
        f.write(f"{alert}\n")

    with open("logs/alerts.json", "a") as f:
        json.dump(alert, f)
        f.write("\n")

    # Blocage automatique
    block_ip(alert["source_ip"], alert)

    # Envoi vers backend Flask
    send_alert(alert)

    # Affiche sur le terminal
    print(f"[ALERTE] {alert['attack_type']} depuis {source_ip} (severity={alert['severity']})")

