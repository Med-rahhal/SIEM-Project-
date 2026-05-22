from flask import Flask, render_template, request, redirect, url_for, session ,jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from db import get_connection
from flask_cors import CORS
from routes.auth import auth_bp
from routes.dashboard import dashboard_bp
from datetime import datetime, timedelta
from routes.models import insert_alert
from flask_socketio import SocketIO

app = Flask(__name__)

CORS(
    app,
    supports_credentials=True,  
    origins=["http://localhost:4200"]  
)
socketio = SocketIO(app, cors_allowed_origins="*")

@app.route("/")
def home():
    return "SIEM Flask Server is running"

@app.route("/test-db")
def test_db():
    conn = get_connection()
    conn.close()
    return jsonify({"status": "OK", "message": "Connexion MySQL ok"})

app.register_blueprint(auth_bp, url_prefix="/api")
app.register_blueprint(dashboard_bp, url_prefix="/api")


@app.route("/api/alerts", methods=["POST"])
def receive_alert():
    data = request.json
    insert_alert(data)

    # Push temps réel vers Angular
    socketio.emit("new_alert", data)

    return jsonify({"status": "ok"}), 200

@app.route("/api/alerts", methods=["GET"])
def get_alertes():
    # get pour afficher au partie frontend Angular
    db =  get_connection()
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT * FROM alerts ORDER BY timestamp DESC")
    rows = cur.fetchall()
    return jsonify(rows)

@app.route("/api/stats", methods=["GET"])
def get_stats():
  
    db = get_connection()
    cur = db.cursor(dictionary=True)

    stats = {}

    #  Nombre total d’alertes
    cur.execute("SELECT COUNT(*) AS total FROM alerts")
    stats["total_alerts"] = cur.fetchone()["total"]

    # Alertes par type d’attaque
    cur.execute("""
        SELECT attack_type, COUNT(*) AS count
        FROM alerts
        GROUP BY attack_type
    """)
    stats["by_attack"] = cur.fetchall()

    #  Alertes par sévérité
    cur.execute("""
        SELECT severity, COUNT(*) AS count
        FROM alerts
        GROUP BY severity
    """)
    stats["by_severity"] = cur.fetchall()

    #  Top IP attaquantes 
    cur.execute("""
        SELECT source_ip, COUNT(*) AS count
        FROM alerts
        GROUP BY source_ip
        ORDER BY count DESC
        LIMIT 5
    """)
    stats["top_sources"] = cur.fetchall()

    return jsonify(stats)


@app.route("/api/alerts", methods=["DELETE"])
def delete_all_alerts():
    db = get_connection()
    cur = db.cursor()
    cur.execute("DELETE FROM alerts")
    db.commit()
    cur.close()
    db.close()
    socketio.emit("alerts_cleared")
    return jsonify({"status": "all_alerts_deleted"}), 200


if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=5000, debug=True)
