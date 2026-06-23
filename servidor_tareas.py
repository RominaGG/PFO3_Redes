import socket
import concurrent.futures
import threading
import time

HOST = '127.0.0.1'
PORT = 5000

def procesar_tarea(conexion_cliente, direccion, tarea):
    nombre_hilo = threading.current_thread().name
    print(f'[{nombre_hilo}] Recibió tarea de {direccion}: {tarea}')

    # Simulamos el tiempo que tarda en procesar una tarea pesada
    time.sleep(15)

    resultado = f'Completado por {nombre_hilo}: La tarea {tarea} fue procesada con éxito'

    try:
        conexion_cliente.sendall(resultado.encode('utf-8'))
    except Exception as e:
        print(f'[{nombre_hilo}] Error enviando respuesta: {e}')
    finally:
        conexion_cliente.close()
        print(f'[{nombre_hilo}] Finalizó y cerró conexión.')

def iniciar_servidor_tareas():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
        servidor.bind((HOST, PORT))
        servidor.listen()

        # ponemos un timeout para poder cerrar el servidor de tareas
        servidor.settimeout(1.0)
        print(f'--- Servidor de Tareas (workers) escuchando en {HOST}: {PORT} ---')

        # pool de 5 hilos
        with concurrent.futures.ThreadPoolExecutor(max_workers=5, thread_name_prefix='Worker') as executor:
            try:
                while True:
                    try:
                        conn, addr = servidor.accept()
                        datos = conn.recv(1024).decode('utf-8')

                        if datos:
                            executor.submit(procesar_tarea, conn, addr, datos)
                    except socket.timeout:
                        pass
            except KeyboardInterrupt:
                print('Apagando el servidor de tareas...')
if __name__ == '__main__':
    iniciar_servidor_tareas()