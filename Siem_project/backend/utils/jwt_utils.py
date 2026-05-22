import jwt
from flask import request
from config import SECRET_KEY

def generate_jwt(payload):
    return jwt.encode(payload, SECRET_KEY, algorithm="HS256")

def decode_jwt():
    token = request.cookies.get("token")
    if not token:
        return None
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
    except:
        return None
