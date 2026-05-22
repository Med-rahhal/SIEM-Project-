from flask import Blueprint
from utils.jwt_utils import  decode_jwt

dashboard_bp = Blueprint("dashboard", __name__)

@dashboard_bp.route("/dashboard")
def dashboard():
    payload =  decode_jwt()

    if not payload:
        return {"message": "Non autorisé"}, 401

    return {
        "message": "Accès autorisé",
        "user_id": payload["user_id"],
       
    }
