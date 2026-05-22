from flask import Blueprint, request, make_response
from werkzeug.security import generate_password_hash, check_password_hash
import jwt
from datetime import datetime, timedelta

from db import get_connection
from config import SECRET_KEY, JWT_EXPIRE_HOURS

auth_bp = Blueprint("auth", __name__)




# -------- REGISTER --------
@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.json

    firstname = data.get("firstname")
    lastname  = data.get("lastname")   
    email     = data.get("email")
    password  = data.get("password")
    role      = "analyste"  

    if not email or not password:
        return {"message": "Champs manquants"}, 400

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    # -------- Vérification email --------
    cursor.execute("SELECT * FROM users WHERE email=%s", (email,))
    existing_user = cursor.fetchone()
    if existing_user:
        cursor.close()
        conn.close()
        return {"message": "Email déjà utilisé"}, 400

    # -------- Hachage mot de passe --------
    from werkzeug.security import generate_password_hash
    password_hash = generate_password_hash(password)

    # -------- Insertion --------
    try:
        cursor.execute(
            "INSERT INTO users(firstname, lastname, email, password, role) VALUES(%s,%s,%s,%s,%s)",
            (firstname, lastname, email, password_hash, role)
        )
        conn.commit()
    except Exception as e:
        return {"message": "Erreur lors de la création de l'utilisateur"}, 500
    finally:
        cursor.close()
        conn.close()

    return {"message": "Utilisateur créé avec succès"}, 201



# -------- LOGIN --------
@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json
    email = data.get("email")
    password = data.get("password")

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(
        "SELECT * FROM users WHERE email=%s",
        (email,)
    )
    user = cursor.fetchone()
    print("EMAIL REÇU :", email)
    print("USER DB :", password)
    cursor.close()
    conn.close()

    if not user or not check_password_hash(user["password"], password):
        return {"message": "Login incorrect"}, 401

    payload = {
       "user_id": user["id"],
       "role": user["role"],
       "exp": datetime.utcnow() + timedelta(hours=JWT_EXPIRE_HOURS)
    }
  
    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")

    response = make_response({
        "message": "Connexion réussie",
        "user": {"id": user["id"], "role": user["role"]}
    })
    response.set_cookie(  
        "token",
        token,
        httponly=True,
        secure=False,   # HTTP 
        samesite="Lax"
    )
    return response

