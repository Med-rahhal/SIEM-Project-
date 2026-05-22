import requests

FLASK_ENDPOINT = "http://192.168.0.164:5000/api/alerts"

def send_alert(alert):
    try:
        requests.post(FLASK_ENDPOINT, json=alert, timeout=2)
    except Exception as e:
        print(f"[!] Erreur envoi alerte: {e}")

