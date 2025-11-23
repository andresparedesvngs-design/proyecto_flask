from flask import Flask, render_template, request

app = Flask(__name__)


# Ejercicio 1 - Cálculo de compra de pinturas
@app.route('/')
def index():
    return render_template('index.html')


@app.route('/ejercicio1')
def ejercicio1():
    return render_template('ejercicio1.html')


@app.route('/calcular', methods=['POST'])
def calcular():
    nombre = request.form['nombre']
    edad = int(request.form['edad'])
    cantidad_tarros = int(request.form['cantidad'])

    precio_tarro = 9000
    total_sin_descuento = cantidad_tarros * precio_tarro

    # Cálculo del descuento según la edad
    if 18 <= edad <= 30:
        descuento = 0.15
    elif edad > 30:
        descuento = 0.25
    else:
        descuento = 0

    total_con_descuento = total_sin_descuento * (1 - descuento)

    return render_template('resultado1.html',
                           nombre=nombre,
                           total_sin_descuento=total_sin_descuento,
                           total_con_descuento=total_con_descuento,
                           descuento=descuento * 100)


# Ejercicio 2 - Validación de usuarios
@app.route('/ejercicio2')
def ejercicio2():
    return render_template('ejercicio2.html')


@app.route('/validar', methods=['POST'])
def validar():
    usuario = request.form['usuario']
    password = request.form['password']

    # Usuarios predefinidos
    usuarios = {
        'juan': {'password': 'admin', 'rol': 'administrador'},
        'pepe': {'password': 'user', 'rol': 'usuario'}
    }

    if usuario in usuarios and usuarios[usuario]['password'] == password:
        rol = usuarios[usuario]['rol']
        mensaje = f"Bienvenido {rol} {usuario}"
        return render_template('resultado2.html', mensaje=mensaje, tipo='exito')
    else:
        mensaje = "Usuario o contraseña incorrectos"
        return render_template('resultado2.html', mensaje=mensaje, tipo='error')


if __name__ == '__main__':
    app.run(debug=True)