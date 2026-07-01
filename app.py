import os
from flask import Flask, render_template
import pymysql

# Configuramos Flask explicitando que busque la carpeta templates en la raíz actual
app = Flask(__name__, template_folder='templates')

def obtener_conexion():
    return pymysql.connect(
        host=os.environ.get('DB_HOST', '127.0.0.1'),
        user=os.environ.get('DB_USER', 'root'),
        password=os.environ.get('DB_PASSWORD', ''), 
        database=os.environ.get('DB_NAME', 'crossfit_box'),
        cursorclass=pymysql.cursors.DictCursor
    )

# Ruta base principal
@app.route('/')
@app.route('/index')
def hola_mundo():
    status_db = "Pendiente de probar"
    try:
        conexion = obtener_conexion()
        with conexion.cursor() as cursor:
            cursor.execute("SELECT VERSION() AS version;")
            resultado = cursor.fetchone()
            status_db = f"¡Conectado exitosamente! Versión de MySQL: {resultado['version']}"
        conexion.close()
    except Exception as e:
        status_db = f"No se pudo conectar a MySQL local: {str(e)}"

    return render_template('index.html', mensaje="¡Hola Mundo desde Python!", db_info=status_db)

if __name__ == '__main__':
    app.run(debug=True, port=8080)