from flask import Blueprint, render_template, request, redirect, url_for
from database import db 

historiales_bp = Blueprint('historiales', __name__)

@historiales_bp.route('/')
def mostrar_historiales():
    historiales = db.historiales.find()
    return render_template('historiales.html', historiales=historiales)

@historiales_bp.route('/nuevo')
def form_historiales():
    return render_template('formhistoriales.html')

@historiales_bp.route('/guardar', methods=['POST'])
def guardar_historial():
    if request.method == 'POST':
        nuevo_historial = {
            'id_mascota': request.form['id_mascota'],
            'fecha': request.form['fecha'],
            'diagnostico': request.form['diagnostico'],
            'tratamiento': request.form['tratamiento'],
            'vacunas': request.form['vacunas'],
            'cirugia': request.form['cirugia']
        }
        
        db.historiales.insert_one(nuevo_historial)
        return redirect(url_for('historiales.mostrar_historiales'))