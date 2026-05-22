from database import db
from models.medico_model import Medico

class MedicoController:
    @staticmethod
    def obtener_todos():
        return Medico.query.all()

    @staticmethod
    def obtener_por_id(id_medico):
        return Medico.query.get_or_404(id_medico)

    @staticmethod
    def crear(nombre, especialidad, telefono, correo):
        nuevo_medico = Medico(nombre=nombre, especialidad=especialidad, telefono=telefono, correo=correo)
        db.session.add(nuevo_medico)
        db.session.commit()

    @staticmethod
    def editar(id_medico, nombre, especialidad, telefono, correo):
        medico = Medico.query.get_or_404(id_medico)
        medico.nombre = nombre
        medico.especialidad = especialidad
        medico.telefono = telefono
        medico.correo = correo
        db.session.commit()

    @staticmethod
    def eliminar(id_medico):
        medico = Medico.query.get_or_404(id_medico)
        db.session.delete(medico)
        db.session.commit()