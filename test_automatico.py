import subprocess
import time
import requests
import socket
import threading
import os

def enviar_tarea_simulada(id_cliente):
    ''' Funcion para simular un cliente individual enviando tarea'''
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as cliente:
            cliente.connect(('127.0.0.1', 5000))
            mensaje = f'Usuario: test_bot_{id_cliente} | Tarea: Procesar lote de datos.'

            cliente.sendall(mensaje.encode('utf-8'))
            respuesta = cliente.recv(1024)
            print(f" [Cliente {id_cliente}] Recibió: {respuesta.decode('utf-8')}")
    except Exception as e:
        print(f' [Cliente {id_cliente}] Error de conexión: {e}')

def ejecutar_pruebas():
    print('==============================================')
    print(' INICIANDO ENTORNO DE PRUEBAS AUTOMATIZADO')
    print('==============================================')

    # Levantamos los servidores en segundo plano
    print('[*] Levantando servidor de autenticación (puerto 5001)...')

    # stdout=subprocess.DEVNULL oculta los mensaje de la consola para mayor claridad
    proceso_auth = subprocess.Popen(['python', 'servidor_auth.py'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    print('[*] Levantando el servidor de tareas (puerto 5000)...')
    proceso_tareas = subprocess.Popen(['python', 'servidor_tareas.py'])

    # Le damos 3 segundos al sistema operativo para que termine de abrir los puertos.
    print('[*]Esperando a los servidores...')
    time.sleep(3)

    print('--- COMENZANDO BATERÍA DE PRUEBAS DE CLIENTE ---\n')

    # Prueba 1: Registro de usuario
    print('\n--> Prueba 1: Registro de usuario')
    try:
        res_reg = requests.post('http://127.0.0.1:5001/registro', json={'usuario': 'profesor_test', 'contrasenia': '123'})
        print(f'Respuesta del servidor: {res_reg.json()}')
    except Exception as e:
        print(f' [Error] No se pudo conectar: {e}')

    # Prueba 2: Login 
    print('\n--> Prueba 2: Inicio de sesión')
    try:
        res_login = requests.post('http://127.0.0.1:5001/login', json={'usuario': 'profesor_test', 'contrasenia': '123'})
        print(f' Respuesta del servidor: {res_login.json()}')
    except Exception as e:
        print(f'[Error] No se pudo conectar: {e}')

    # Prueba 3: Enviar tareas (Socket TCP)
    print('\n--> Prueba 3: Ennvio de tarea distribuida a los Workers')

    hilos_clientes = []
    for i in range(1,6):
        hilo = threading.Thread(target=enviar_tarea_simulada, args=(i,))
        hilos_clientes.append(hilo)
        hilo.start()

    for hilo in hilos_clientes:
        hilo.join()

    print('\n==========================================')
    print(' PRUEBAS FINALIZADAS - APAGANDO ENTORNO')
    print('\n==========================================')

    # Apagamos los servidores
    proceso_auth.terminate()
    proceso_tareas.terminate()

if __name__ == '__main__':
    # Antes de correr la prueba, borramos la bd para evitar error de 'Usuario ya existe'
    import os
    if os.path.exists('tareas.db'):
        os.remove('tareas.db')
        print('[*] Base de datos de prueba limpiada')

    ejecutar_pruebas() 