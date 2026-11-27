
from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    nombre = None
    total = 0
    descuento = 0
    total_pagar = 0

    if request.method == 'POST':
        nombre = request.form['nombre']
        edad = int(request.form['edad'])
        cantidad = int(request.form['cantidad'])

        total = cantidad * 9000

        if 18 <= edad <= 30:
            descuento = total * 0.15
        elif edad > 30:
            descuento = total * 0.25

        total_pagar = total - descuento

    return render_template(
        'ejercicio1.html',
        nombre=nombre,
        total=total,
        descuento=descuento,
        total_pagar=total_pagar
    )


@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    resultado = None

    if request.method == 'POST':
        usuario = request.form['usuario']
        password = request.form['password']

        if usuario == 'juan' and password == 'admin':
            resultado = 'Bienvenido administrador juan'
        elif usuario == 'pepe' and password == 'user':
            resultado = 'Bienvenido usuario pepe'
        else:
            resultado = 'Usuario o contraseña incorrectos'

    return render_template('ejercicio2.html',
                           resultado=resultado)

if __name__ == '__main__':
    app.run(debug=True)
