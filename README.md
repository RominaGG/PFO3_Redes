# PFO 3: Rediseño como Sistema Distribuido (Cliente-Servidor)

Este proyecto transforma un sistema monolítico de gestión de tareas en una arquitectura distribuida utilizando **Sockets TCP** y **Python**.
El sistema separa la autenticación web del procesamiento intensivo de tareas mediante un pool de workers.

## Diagrama de la Arquitectura

![Diagrama del Sistema](/img/Diagrama_Arq.png)

## Estructura del Proyecto

* `servidor_auth.py`:Microservicio HTTP (Flask) en el puerto 5001 encargado del registro, inicio de sesión y gestión de la bd con contraseña hasheada
* `servidor_tareas.py`: Servidor TCP en el puerto 5000 que recibe peticiones y las distribuye asíncronamente a un *Pool de hilos* (5 Workers).
* `cliente.py`: Interfaz de consola interactiva para el usuario.
* `test_automatico.py`: Script de pruebas de integración para validar el sistema completo.

## Cómo ejecutar el proyecto

### Opción A: Prueba automatizada (Recomendado)
Para evaluar el sistema rápidamente, podés ejecutar el script de testeo automático. Este script levantará ambos servidores en segundo plano, simulará el registro/ login HTTP y enviará 5 tareas concurrentes por Sockets para demostrar el paralelismo de los workers

```bash
python test_automatico.py
```
### Opción B: Ejecución Manual
Para levantar el entorno manualmente es necesario abrir tres terminales distintasy ejecutar los archivos en el siguiente orden:
1. **Terminal 1 (Autenticación):**  `python servidor_auth.py`
2. **Terminal 2 (Workers):** `python servidor_tareas.py`
3. **Terminal 3 (Cliente):** `python cliente.py`

## Evidencia de Ejecución
A continuación se muestra la salida del script de pruebas automáticas

![Captura de pruebas automáticas](/img/pruebas_1.png)
![Captura de pruebas automáticas](/img/pruebas_2.png)

## Tecnologías usadas
* **Python** (Librerías estándar: `socket`, `threading`, `concurrent.futures`, `subprocess`)
* **Flask & Werkzeug** (API REST y Seguridad /Hasheo)
* **SQLite** (Almacenamiento local)
* **Requests** (Consumo de API desde el cliente)

