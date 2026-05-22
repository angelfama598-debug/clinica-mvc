from flask import Blueprint, render_template, request, redirect, url_for, flash
from controllers.medico_controller import MedicoController

medico_blueprint = Blueprint('medico_view', __name__)

@medico_blueprint.route('/')
def listar_medicos():
    medicos = MedicoController.obtener_todos()
    return render_template('medico/index.html', medicos=medicos)

@medico_blueprint.route('/crear', methods=['GET', 'POST'])
def crear_medico():
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        especialidad = request.form.get('especialidad')
        telefono = request.form.get('telefono')
        correo = request.form.get('correo')
        
        if not nombre or not especialidad or not telefono or not correo:
            flash('Todos los campos son obligatorios.', 'danger')
            return redirect(url_for('medico_view.crear_medico'))
            
        MedicoController.crear(nombre, especialidad, telefono, correo)
        flash('Médico registrado con éxito.', 'success')
        return redirect(url_for('medico_view.listar_medicos'))
    return render_template('medico/create.html')

@medico_blueprint.route('/editar/<int:id_medico>', methods=['GET', 'POST'])
def editar_medico(id_medico):
    medico = MedicoController.obtener_por_id(id_medico)
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        especialidad = request.form.get('especialidad')
        telefono = request.form.get('telefono')
        correo = request.form.get('correo')
        
        MedicoController.editar(id_medico, nombre, especialidad, telefono, correo)
        flash('Médico actualizado con éxito.', 'success')
        return redirect(url_for('medico_view.listar_medicos'))
    return render_template('medico/edit.html', medico=medico)

@medico_blueprint.route('/eliminar/<int:id_medico>')
def eliminar_medico(id_medico):
    MedicoController.eliminar(id_medico)
    flash('Médico eliminado correctamente.', 'warning')
    return redirect(url_for('medico_view.listar_medicos'))