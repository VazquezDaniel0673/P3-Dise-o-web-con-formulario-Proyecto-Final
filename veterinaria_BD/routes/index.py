from flask import Blueprint, render_template
from database import db

index_bp = Blueprint('index', __name__)

@index_bp.route("/")
def dashboard():
    total_clientes     = db['clientes'].count_documents({})
    total_pacientes    = db['pacientes'].count_documents({})
    total_productos    = db['productos'].count_documents({})
    total_historiales  = db['historiales'].count_documents({})
    total_empleados    = db['empleados'].count_documents({})
    
    return render_template('index.html',
        total_clientes=total_clientes,
        total_pacientes=total_pacientes,
        total_productos=total_productos,
        total_historiales=total_historiales,
        total_empleados=total_empleados
    )