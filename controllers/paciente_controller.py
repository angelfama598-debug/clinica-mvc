from database import db
from models.paciente_model import Paciente

class PacienteController:
    @staticmethod
    def obtener_todos():
        return Paciente.query.all()

    @staticmethod
    def obtener_por_id(id_paciente):
        return Paciente.query.get_or_404(id_paciente)

    @staticmethod
    def crear(nombre, edad, direccion, telefono):
        nuevo_paciente = Paciente(nombre=nombre, edad=edad, direccion=direccion, telefono=telefono)
        db.session.add(nuevo_paciente)
        db.session.commit()

    @staticmethod
    def editar(id_paciente, nombre, edad, direccion, telefono):
        paciente = Paciente.query.get_or_404(id_paciente)
        paciente.nombre = nombre
        paciente.edad = edad
        paciente.direccion = direccion
        paciente.telefono = telefono
        db.session.commit()

    @staticmethod
    def eliminar(id_paciente):
        paciente = Paciente.query.get_or_404(id_paciente)
        db.session.delete(paciente)
        db.session.commit()