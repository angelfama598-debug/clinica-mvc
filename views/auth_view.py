from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from controllers.auth_controller import AuthController

auth_blueprint = Blueprint('auth_view', __name__)

@auth_blueprint.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        usuario = AuthController.verificar_credenciales(username, password)
        if usuario:
            session['user_id'] = usuario.id_usuario
            session['username'] = usuario.username
            flash(f'¡Bienvenido de nuevo, {usuario.username}!', 'success')
            return redirect(url_for('paciente_view.listar_pacientes'))
        else:
            flash('Usuario o contraseña incorrectos.', 'danger')
            
    return render_template('auth/login.html')

@auth_blueprint.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if not username or not password:
            flash('Todos los campos son obligatorios.', 'danger')
            return redirect(url_for('auth_view.register'))
            
        exito = AuthController.registrar_usuario(username, password)
        if exito:
            flash('Usuario registrado con éxito. Ya puedes iniciar sesión.', 'success')
            return redirect(url_for('auth_view.login'))
        else:
            flash('El nombre de usuario ya está en uso.', 'danger')
            
    return render_template('auth/register.html')

@auth_blueprint.route('/logout')
def logout():
    session.clear()
    flash('Sesión cerrada correctamente.', 'info')
    return redirect(url_for('auth_view.login'))