from flask import Blueprint, render_template, request, redirect, url_for, flash
from controllers.consulta_controller import ConsultaController
from controllers.medico_controller import MedicoController
from controllers.paciente_controller import PacienteController
from models.consulta_model import Consulta
from datetime import datetime

consulta_blueprint = Blueprint('consulta_view', __name__)

# CONFIGURADO CON FILTRO DE FECHAS (EXTRA)
@consulta_blueprint.route('/')
def listar_consultas():
    fecha_inicio = request.args.get('fecha_inicio')
    fecha_fin = request.args.get('fecha_fin')
    
    query = Consulta.query
    
    # Si el usuario filtra por fechas, aplicamos el filtro a la consulta de la BD
    if fecha_inicio and fecha_fin:
        f_inicio = datetime.strptime(fecha_inicio, '%Y-%m-%d').date()
        f_fin = datetime.strptime(fecha_fin, '%Y-%m-%d').date()
        query = query.filter(Consulta.fecha.between(f_inicio, f_fin))
        
    consultas = query.order_by(Consulta.fecha.desc()).all()
    return render_template('consulta/index.html', consultas=consultas, fecha_inicio=fecha_inicio, fecha_fin=fecha_fin)

@consulta_blueprint.route('/crear', methods=['GET', 'POST'])
def crear_consulta():
    medicos = MedicoController.obtener_todos()
    pacientes = PacienteController.obtener_todos()
    
    if request.method == 'POST':
        fecha = request.form.get('fecha')
        diagnostico = request.form.get('diagnostico')
        tratamiento = request.form.get('tratamiento')
        id_medico = request.form.get('id_medico')
        id_paciente = request.form.get('id_paciente')
        
        if not fecha or not diagnostico or not tratamiento or not id_medico or not id_paciente:
            flash('Por favor llena todos los campos obligatorios.', 'danger')
            return redirect(url_for('consulta_view.crear_consulta'))
            
        ConsultaController.crear(fecha, diagnostico, tratamiento, int(id_medico), int(id_paciente))
        flash('Consulta registrada con éxito.', 'success')
        return redirect(url_for('consulta_view.listar_consultas'))
        
    return render_template('consulta/form.html', action="Crear", medicos=medicos, pacientes=pacientes, consulta=None)

@consulta_blueprint.route('/editar/<int:id_consulta>', methods=['GET', 'POST'])
def editar_consulta(id_consulta):
    consulta = ConsultaController.obtener_por_id(id_consulta)
    medicos = MedicoController.obtener_todos()
    pacientes = PacienteController.obtener_todos()
    
    if request.method == 'POST':
        fecha = request.form.get('fecha')
        diagnostico = request.form.get('diagnostico')
        tratamiento = request.form.get('tratamiento')
        id_medico = request.form.get('id_medico')
        id_paciente = request.form.get('id_paciente')
        
        ConsultaController.editar(id_consulta, fecha, diagnostico, tratamiento, int(id_medico), int(id_paciente))
        flash('Consulta actualizada con éxito.', 'success')
        return redirect(url_for('consulta_view.listar_consultas'))
        
    return render_template('consulta/form.html', action="Editar", medicos=medicos, pacientes=pacientes, consulta=consulta)

@consulta_blueprint.route('/eliminar/<int:id_consulta>')
def eliminar_consulta(id_consulta):
    ConsultaController.eliminar(id_consulta)
    flash('Consulta eliminada correctamente.', 'warning')
    return redirect(url_for('consulta_view.listar_consultas'))