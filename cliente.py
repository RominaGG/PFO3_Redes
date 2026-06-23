import socket
import requests

# Misma configuracion del servidor
AUTH_URL = 'http://127.0.0.1:5001'
TAREAS_HOST = '127.0.0.1'
TAREAS_PORT = 5000

def registrar():
    print('\n-- Nuevo Registro --')
    usuario = input('Ingrese nombre de usuario: ')
    contrasenia = input('Ingrese contraseña: ')

    try:
        respuesta = requests.post(f'{AUTH_URL}/registro', json={'usuario':usuario, 'contrasenia': contrasenia })
        print('Respuesta: ', respuesta.json())

    except Exception:
        print('Error al conectar con el servidor de autenticación.')

def iniciar_sesion():
    print('\n-- Iniciar Sesion --')
    usuario = input('Ingrese nombre de usuario: ')
    contrasenia = input('Ingrese contraseña: ')

    try:
        respuesta = requests.post(f'{AUTH_URL}/login', json={'usuario': usuario, 'contrasenia': contrasenia})
        data = respuesta.json()
        print('Respuesta: ', data)

        if respuesta.status_code == 200:
            return True, usuario
    except Exception:
        print('Error al conectar con el servidor de autenticación.')

    return False, None

def enviar_tarea(usuario):
    print(f'\n-- Enviar tarea como {usuario} --')
    tarea = input('Escribi la tarea a procesar (o Cancelar)')

    if tarea.lower() == 'cancelar':
        return
    
    mensaje = f'Usuario: {usuario} | Tarea: {tarea}'

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as cliente:
            cliente.connect((TAREAS_HOST, TAREAS_PORT))
            cliente.sendall(mensaje.encode('utf-8'))

            print('Enviando...esperando procesamiento de los workers...')
            respuesta = cliente.recv(1024)
            print(f"-> Servidor de tareas responde: {respuesta.decode('utf-8')}")
    except ConnectionRefusedError:
        print('Error: No se pudo conectar al servidor de tareas.')


if __name__ == '__main__':
    logueado = False
    usuario_actual = None
    try: 
        while True:
            print('\n-- Sistema de Gestión Distribuido --')
            if not logueado:
                print('1. Registrarse')
                print('2. Iniciar sesión')
                print('3. Salir')

                opcion = input('Elija una opción: ')

                if opcion == '1':
                    registrar()
                elif opcion == '2':
                    logueado, usuario_actual = iniciar_sesion()
                elif opcion == '3':
                    print('Saliendo...')
                    break
                else:
                    print('Opción no válida.')
            else:
                print(f'Bienvenido/a, {usuario_actual}!')
                print('1. Enviar una tarea al Pool de Workers')
                print('2. Cerrar sesión')
            
                opcion = input('Elija una opción: ')
                if opcion == '1':
                    enviar_tarea(usuario_actual)
                elif opcion == '2':
                    logueado = False
                    usuario_actual = None
                    print("Sesión cerrada.")
                else:
                    print('Opción inválida.')
    except (KeyboardInterrupt, EOFError):
        print("\n\n[!] Cierre forzado detectado. Desconectando el cliente de forma segura...")
