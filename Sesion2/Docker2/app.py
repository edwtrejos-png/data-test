from flask import Flask

#Crear una instancia de la clase Flask y con el nombre del modulo name
app = Flask(__name__)

# Ruta 1
@app.route('/api/hello')
def hello():
    """
     Get hello

     Retorna mensaje de conexion
    """
    return 'Hola mundo desde docker'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)