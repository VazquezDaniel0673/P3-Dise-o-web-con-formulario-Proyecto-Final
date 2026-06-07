from flask import Blueprint, render_template, request, redirect, url_for
from database import db 

empleados_bp = Blueprint('empleados', __name__)

@empleados_bp.route('/')
def mostrar_empleados():
    empleados = db.empleados.find()
    return render_template('empleados.html', empleados=empleados)

@empleados_bp.route('/nuevo')
def form_empleados():
    return render_template('formempleados.html')

@empleados_bp.route('/guardar', methods=['POST'])
def guardar_empleado():
    if request.method == 'POST':
        nuevo_empleado = {
            'id_empleado': request.form['id_empleado'],
            'nombre': request.form['nombre'],
            'cargo': request.form['cargo'],
            'contacto': request.form['contacto'],
            'sueldo': request.form['sueldo'],
            'direccion': request.form['direccion'],
            'rfc': request.form['rfc'],
            'curp': request.form['curp'],
            'horario': request.form['horario']
        }
        
        db.empleados.insert_one(nuevo_empleado)
        return redirect(url_for('empleados.mostrar_empleados'))