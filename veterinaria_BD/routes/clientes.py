from flask import Blueprint, render_template, request, redirect, url_for
from database import db 

clientes_bp = Blueprint('clientes', __name__)

@clientes_bp.route('/')
def mostrar_clientes():
    clientes = db.clientes.find()
    return render_template('clientes.html', clientes=clientes)

@clientes_bp.route('/nuevo')
def form_clientes():
    return render_template('formclientes.html')

@clientes_bp.route('/guardar', methods=['POST'])
def guardar_cliente():
    if request.method == 'POST':
        nuevo_cliente = {
            'id_cliente': request.form['id_cliente'],
            'nombre_dueno': request.form['nombre_dueno'],
            'nombre_mascota': request.form['nombre_mascota'],
            'direccion': request.form['direccion'],
            'telefono': request.form['telefono'],
            'tel_emergencia': request.form['tel_emergencia']
        }
        
        db.clientes.insert_one(nuevo_cliente)
        
        return redirect(url_for('clientes.mostrar_clientes'))