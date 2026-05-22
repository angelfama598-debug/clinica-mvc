from database import db

class Paciente(db.Model):
    __tablename__ = 'pacientes'
    
    id_paciente = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    edad = db.Column(db.Integer, nullable=False)
    direccion = db.Column(db.String(200), nullable=False)
    telefono = db.Column(db.String(20), nullable=False)
    
    # Relación: Un paciente puede tener muchas consultas [cite: 34]
    consultas = db.relationship('Consulta', backref='paciente', lazy=True, cascade="all, delete-orphan")