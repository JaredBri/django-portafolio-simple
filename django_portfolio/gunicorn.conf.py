# Gunicorn lee este archivo solo al iniciar en Render.
# Varios procesos e hilos: una visita lenta ya no bloquea a las demas.
workers = 2
threads = 4
# Tiempo extra para subir videos desde el admin
timeout = 120
