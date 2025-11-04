from flask import Flask, render_template, request
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)
app.secret_key = os.environ.get('SESSION_SECRET', 'dev-secret-key-ecocamilo-2025')

recycling_data = [
    {'mes': 'Octubre 2024', 'month': 'October 2024', 'peso': '75,1 kg', 'valor': '$97.100'},
    {'mes': 'Febrero 2025', 'month': 'February 2025', 'peso': '86 kg', 'valor': '$97.200'},
    {'mes': 'Marzo 2025', 'month': 'March 2025', 'peso': '71 kg', 'valor': '$92.700'},
    {'mes': 'Mayo 2025', 'month': 'May 2025', 'peso': '85 kg', 'valor': '$97.000'},
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/jornadas')
def jornadas():
    return render_template('jornadas.html', recycling_data=recycling_data)

@app.route('/consejos')
def consejos():
    return render_template('consejos.html')

@app.route('/bazar')
def bazar():
    return render_template('bazar.html')

@app.route('/alianzas')
def alianzas():
    return render_template('alianzas.html')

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
