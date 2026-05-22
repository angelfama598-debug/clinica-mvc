from flask import Flask, redirect, url_for, session, request
from database import db

# Importar las vistas
from views.medico_view import medico_blueprint
from views.paciente_view import paciente_blueprint
from views.consulta_view import consulta_blueprint
from views.auth_view import auth_blueprint # NUEVO

from models.medico_model import Medico
from models.paciente_model import Paciente
from models.consulta_model import Consulta
from models.user_model import Usuario

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///clinica.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'mi_clave_secreta_super_segura'

db.init_app(app)

# Registrar todos los Blueprints
app.register_blueprint(medico_blueprint, url_prefix='/medicos')
app.register_blueprint(paciente_blueprint, url_prefix='/pacientes')
app.register_blueprint(consulta_blueprint, url_prefix='/consultas')
app.register_blueprint(auth_blueprint, url_prefix='/auth') # NUEVO

# MIDDLEWARE DE PROTECCIÓN: Bloquea accesos no autorizados a las vistas de la clínica
@app.before_request
def verificar_autenticacion():
    # Rutas que se pueden ver libremente sin estar logueado
    rutas_publicas = ['auth_view.login', 'auth_view.register', 'static']
    
    if request.endpoint and request.endpoint not in rutas_publicas:
        if 'user_id' not in session:
            return redirect(url_for('auth_view.login'))

@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('paciente_view.listar_pacientes'))
    return redirect(url_for('auth_view.login'))

with app.app_context():
    db.create_all()

import os 

if __name__ == '__main__':
    puerto = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=puerto, debug=False)