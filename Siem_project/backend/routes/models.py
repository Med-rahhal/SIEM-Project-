from db import get_connection

def insert_alert(data):
    db = get_connection()
    cursor = db.cursor()

    query = """
    INSERT INTO alerts
    (timestamp, source_ip, source_mac, destination_ip,
     destination_port, protocol, attack_type, severity,
     confidence, action, description)
    VALUES (NOW(), %s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """

    cursor.execute(query, (
        data.get("source_ip"),
        data.get("source_mac"),          
        data.get("destination_ip"),
        data.get("destination_port"),
        data.get("protocol"),
        data.get("attack_type"),
        data.get("severity", "LOW"),     
        data.get("confidence", 0.0),
        data.get("action", "DETECT"),
        data.get("description", "")
    ))

    db.commit()
    cursor.close()
    db.close()

