from flask import Blueprint, request, jsonify
from models.usuario import Usuario
from db import db
import jwt, datetime
from flask import current_app

users_bp = Blueprint("users", __name__, url_prefix="/api/users")

@users_bp.post("/register")
def register():
    data = request.json
    user = Usuario(nombre=data["nombre"], correo=data["correo"])
    user.set_password(data["password"])
    db.session.add(user)
    db.session.commit()
    return jsonify({"msg": "usuario registrado"}), 201

@users_bp.post("/login")
def login():
    data = request.json
    user = Usuario.query.filter_by(correo=data["correo"]).first()

    if not user or not user.check_password(data["password"]):
        return jsonify({"msg": "credenciales incorrectas"}), 401

    token = jwt.encode({
        "user_id": user.id,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=6)
    }, current_app.config["SECRET_KEY"], algorithm="HS256")

    return jsonify({"token": token})
