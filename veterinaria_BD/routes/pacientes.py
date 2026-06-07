from flask import Blueprint, render_template, request, redirect, url_for
from database import db 

pacientes_bp = Blueprint('pacientes', __name__)

@pacientes_bp.route('/')
def mostrar_pacientes():
    pacientes = db.pacientes.find()
    return render_template('pacientes.html', pacientes=pacientes)

@pacientes_bp.route('/nuevo')
def form_pacientes():
    return render_template('formpacientes.html')

@pacientes_bp.route('/guardar', methods=['POST'])
def guardar_paciente():
    if request.method == 'POST':
        nuevo_paciente = {
            'id_mascota': request.form['id_mascota'],
            'nombre': request.form['nombre'],
            'especie': request.form['especie'],
            'dueno': request.form['dueno'],
            'alergia': request.form['alergia'],
            'raza': request.form['raza'],
            'sexo': request.form['sexo'],
            'edad': request.form['edad'],
            'peso': request.form['peso'],
            'vacunas': request.form['vacunas'],
            'no_chip': request.form['no_chip']
        }
        db.pacientes.insert_one(nuevo_paciente)
        return redirect(url_for('pacientes.mostrar_pacientes'))