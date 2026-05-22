from database import db
from models.user_model import Usuario

class AuthController:
    @staticmethod
    def registrar_usuario(username, password):
        # Verificar si el usuario ya existe
        existe = Usuario.query.filter_by(username=username).first()
        if existe:
            return False
        
        nuevo_usuario = Usuario(username=username, password=password)
        db.session.add(nuevo_usuario)
        db.session.commit()
        return True

    @staticmethod
    def verificar_credenciales(username, password):
        usuario = Usuario.query.filter_by(username=username, password=password).first()
        if usuario:
            return usuario
        return None