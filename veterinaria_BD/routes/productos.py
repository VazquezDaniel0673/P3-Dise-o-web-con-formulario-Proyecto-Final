from flask import Blueprint, render_template, request, redirect, url_for
from database import db 

productos_bp = Blueprint('productos', __name__)

@productos_bp.route('/')
def mostrar_productos():
    productos = db.productos.find()
    return render_template('productos.html', productos=productos)

@productos_bp.route('/nuevo')
def form_productos():
    return render_template('formproductos.html')

@productos_bp.route('/guardar', methods=['POST'])
def guardar_producto():
    if request.method == 'POST':
        nuevo_producto = {
            'id_producto': request.form['id_producto'],
            'nombre': request.form['nombre'],
            'categoria': request.form['categoria'],
            'cantidad': request.form['cantidad'],
            'precio': request.form['precio'],
            'proveedor': request.form['proveedor'],
            'caducidad': request.form['caducidad']
        }
        
        db.productos.insert_one(nuevo_producto)
        
        return redirect(url_for('productos.mostrar_productos'))