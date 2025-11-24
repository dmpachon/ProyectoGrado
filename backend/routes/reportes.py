from flask import Blueprint, request, jsonify
from models.reporte import Reporte
from db import db
import jwt
from flask import current_app

reportes_bp = Blueprint("reportes", __name__, url_prefix="/api/reportes")

def get_user_id(auth_header):
    token = auth_header.split(" ")[1]
    data = jwt.decode(token, current_app.config["SECRET_KEY"], algorithms=["HS256"])
    return data["user_id"]

@reportes_bp.post("/")
def crear_reporte():
    user_id = get_user_id(request.headers["Authorization"])
    data = request.json

    reporte = Reporte(
        usuario_id=user_id,
        descripcion=data["descripcion"],
        ubicacion=f"POINT({data['longitud']} {data['latitud']})"
    )

    db.session.add(reporte)
    db.session.commit()
    return jsonify({"msg": "reporte registrado"}), 201

@reportes_bp.get("/")
def listar_reportes():
    reportes = Reporte.query.all()
    res = []
    for r in reportes:
        res.append({
            "id": r.id,
            "descripcion": r.descripcion,
            "fecha": r.fecha_reporte,
            "ubicacion": str(r.ubicacion)
        })
    return jsonify(res)
