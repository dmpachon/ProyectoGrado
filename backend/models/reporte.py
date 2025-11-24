from db import db
from geoalchemy2 import Geography

class Reporte(db.Model):
    __tablename__ = "reportes"
    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey("usuarios.id"))
    descripcion = db.Column(db.Text)
    fecha_reporte = db.Column(db.DateTime)
    ubicacion = db.Column(Geography(geometry_type="POINT", srid=4326))
