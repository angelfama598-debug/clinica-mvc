from database import db
from models.consulta_model import Consulta
from datetime import datetime

class ConsultaController:
    @staticmethod
    def obtener_todas():
        return Consulta.query.all()

    @staticmethod
    def obtener_por_id(id_consulta):
        return Consulta.query.get_or_404(id_consulta)

    @staticmethod
    def crear(fecha_str, diagnostico, tratamiento, id_medico, id_paciente):
        fecha = datetime.strptime(fecha_str, '%Y-%m-%d').date()
        nueva_consulta = Consulta(fecha=fecha, diagnostico=diagnostico, tratamiento=tratamiento, id_medico=id_medico, id_paciente=id_paciente)
        db.session.add(nueva_consulta)
        db.session.commit()

    @staticmethod
    def editar(id_consulta, fecha_str, diagnostico, tratamiento, id_medico, id_paciente):
        consulta = Consulta.query.get_or_404(id_consulta)
        consulta.fecha = datetime.strptime(fecha_str, '%Y-%m-%d').date()
        consulta.diagnostico = diagnostico
        consulta.tratamiento = tratamiento
        consulta.id_medico = id_medico
        consulta.id_paciente = id_paciente
        db.session.commit()

    @staticmethod
    def eliminar(id_consulta):
        consulta = Consulta.query.get_or_404(id_consulta)
        db.session.delete(consulta)
        db.session.commit()