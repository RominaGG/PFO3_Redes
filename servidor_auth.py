import sqlite3
from flask import Flask, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash

# Servidor web
app = Flask(__name__)

# Conectamos la base de datos
def conectar_db():
    conexion = sqlite3.connect('tareas.db')
    conexion.row_factory = sqlite3.Row
    return conexion

# Creamos la tabla usuarios
def crear_tablas():
    db = conectar_db()
    db.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               usuario TEXT UNIQUE NOT NULL,
               contrasenia TEXT NOT NULL)
''')
    db.commit()
    db.close()

@app.route('/registro', methods=['POST'])

def registro():
    datos = request.get_json()
    usuario = datos.get('usuario')
    contrasenia = datos.get('contrasenia')

    if not usuario or not contrasenia:
        return jsonify({'error': 'Faltan datos requeridos'}), 400
    
    # Hasheamos la contraseña
    hash_contrasenia = generate_password_hash(contrasenia)
    db = conectar_db()

    try:
        db.execute('INSERT INTO usuarios (usuario, contrasenia) VALUES (?, ?)', (usuario, hash_contrasenia))
        db.commit()
        respuesta = {'mensaje': f'Usuario {usuario} registrado con éxito'}
        cod_estado = 201
    except sqlite3.IntegrityError:
        respuesta = {'error': 'El usuario ya existe en el sistema'}
        cod_estado = 409
    finally:
        db.close()

    return jsonify(respuesta), cod_estado

@app.route('/login', methods= ['POST'])

def login():
    datos = request.get_json()
    usuario = datos.get('usuario')
    contrasenia = datos.get('contrasenia')

    print("\n--- INTENTO DE LOGIN ---")
    print(f"Usuario que llega del cliente: '{usuario}'")
    print(f"Contraseña que llega del cliente: '{contrasenia}'")

    if not usuario or not contrasenia:
        return jsonify({'error': 'Faltan datos requeridos'}), 400
    
    db = conectar_db()
    usuario_db = db.execute('SELECT * FROM usuarios WHERE usuario = ?', (usuario,)).fetchone()
    db.close()

    if usuario_db is None:
        print(f"-> ERROR: No se encontró al usuario '{usuario}' en la base de datos.")
        return jsonify({'error': 'Credenciales inválidas'}), 401
    
    hash_en_db = usuario_db['contrasenia']
    print(f"-> Usuario encontrado. Hash guardado: {hash_en_db}")
    
    if check_password_hash(hash_en_db, contrasenia):
        print("-> ÉXITO: Las contraseñas coinciden.")
        return jsonify({'mensaje': 'Inicio de sesión exitoso!'}), 200
    else:
        print("-> ERROR: La contraseña escrita no coincide con el hash guardado.")
        return jsonify({'error': 'Credenciales inválidas'}), 401

if __name__ == '__main__':
    crear_tablas()
    # corremos Flask en el puerto 5001 para q no choque
    app.run(port=5001, debug=True)