from flask import Flask
from routes.users import users_bp
from routes.reportes import reportes_bp
from db import init_db

app = Flask(__name__)
app.config['SECRET_KEY'] = "clave_super_secreta"

init_db(app)

app.register_blueprint(users_bp)
app.register_blueprint(reportes_bp)

# RUTA PRINCIPAL
@app.route("/")
def inicio():
   return "Backend Flask funcionando correctamente"


if __name__ == "__main__":
    app.run(debug=True)
