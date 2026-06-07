from flask import Flask

from database import db

app = Flask(__name__)

from routes.index import index_bp
from routes.clientes import clientes_bp
from routes.pacientes import pacientes_bp
from routes.historiales import historiales_bp
from routes.empleados import empleados_bp
from routes.productos import productos_bp

app.register_blueprint(index_bp)
app.register_blueprint(clientes_bp, url_prefix='/clientes')
app.register_blueprint(pacientes_bp, url_prefix='/pacientes')
app.register_blueprint(historiales_bp, url_prefix='/historiales')
app.register_blueprint(empleados_bp, url_prefix='/empleados')
app.register_blueprint(productos_bp, url_prefix='/productos')

if __name__ == "__main__":
    app.run(debug=True)