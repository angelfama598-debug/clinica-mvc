from flask import Blueprint, render_template, request, redirect, url_for, flash
from controllers.paciente_controller import PacienteController
from models.consulta_model import Consulta  # Necesario para el historial

paciente_blueprint = Blueprint('paciente_view', __name__)

@paciente_blueprint.route('/')
def listar_pacientes():
    pacientes = PacienteController.obtener_todos()
    return render_template('paciente/index.html', pacientes=pacientes)

@paciente_blueprint.route('/crear', methods=['GET', 'POST'])
def crear_paciente():
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        edad = request.form.get('edad')
        direccion = request.form.get('direccion')
        telefono = request.form.get('telefono')
        
        if not nombre or not edad or not direccion or not telefono:
            flash('Todos los campos son obligatorios.', 'danger')
            return redirect(url_for('paciente_view.crear_paciente'))
            
        PacienteController.crear(nombre, int(edad), direccion, telefono)
        flash('Paciente registrado con éxito.', 'success')
        return redirect(url_for('paciente_view.listar_pacientes'))
    return render_template('paciente/create.html')

@paciente_blueprint.route('/editar/<int:id_paciente>', methods=['GET', 'POST'])
def editar_paciente(id_paciente):
    paciente = PacienteController.obtener_por_id(id_paciente)
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        edad = request.form.get('edad')
        direccion = request.form.get('direccion')
        telefono = request.form.get('telefono')
        
        PacienteController.editar(id_paciente, nombre, int(edad), direccion, telefono)
        flash('Paciente actualizado con éxito.', 'success')
        return redirect(url_for('paciente_view.listar_pacientes'))
    return render_template('paciente/edit.html', paciente=paciente)

@paciente_blueprint.route('/eliminar/<int:id_paciente>')
def eliminar_paciente(id_paciente):
    PacienteController.eliminar(id_paciente)
    flash('Paciente eliminado correctamente.', 'warning')
    return redirect(url_for('paciente_view.listar_pacientes'))

# ==========================================
# EXTRA: PANEL ADMINISTRATIVO E HISTORIAL MÉDICO
# ==========================================
@paciente_blueprint.route('/historial/<int:id_paciente>')
def ver_historial(id_paciente):
    paciente = PacienteController.obtener_por_id(id_paciente)
    # Obtenemos las consultas del paciente ordenadas desde la más reciente
    historial = Consulta.query.filter_by(id_paciente=id_paciente).order_by(Consulta.fecha.desc()).all()
    return render_template('paciente/historial.html', paciente=paciente, historial=historial)