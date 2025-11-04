from flask import Flask, render_template, request
import os

app = Flask(__name__)
app.secret_key = os.environ.get('SESSION_SECRET', 'dev-secret-key-ecomitted-2024')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/recomendaciones')
def recomendaciones():
    return render_template('recomendaciones.html')

@app.route('/motivacion')
def motivacion():
    return render_template('motivacion.html')

@app.route('/prae')
def prae():
    return render_template('prae.html')

@app.route('/contacto', methods=['GET', 'POST'])
def contacto():
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        correo = request.form.get('correo')
        mensaje = request.form.get('mensaje')
        return render_template('contacto.html', mensaje_enviado=True)
    return render_template('contacto.html', mensaje_enviado=False)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
