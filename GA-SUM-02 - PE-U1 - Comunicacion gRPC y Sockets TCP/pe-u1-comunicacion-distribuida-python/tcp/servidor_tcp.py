import socket
import json
import threading


class ServidorTCP:
    def __init__(self, nodo, host="localhost"):
        self.nodo = nodo
        self.host = host
        self.puerto = nodo.puerto

    def iniciar(self):
        servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        servidor.bind((self.host, self.puerto))
        servidor.listen(5)

        print(f"{self.nodo.nombre} TCP iniciado en {self.host}:{self.puerto}", flush=True)

        while True:
            conexion, direccion = servidor.accept()
            hilo = threading.Thread(
                target=self.atender_cliente,
                args=(conexion, direccion)
            )
            hilo.start()

    def atender_cliente(self, conexion, direccion):
        try:
            datos = conexion.recv(1024).decode("utf-8")

            if datos:
                mensaje_recibido = json.loads(datos)

                timestamp_recibido = mensaje_recibido["timestamp"]
                timestamp_actualizado = self.nodo.recibir_mensaje(timestamp_recibido)

                respuesta = {
                    "sender": self.nodo.nombre,
                    "timestamp": timestamp_actualizado,
                    "message": f"Mensaje recibido por {self.nodo.nombre}"
                }

                conexion.send(json.dumps(respuesta).encode("utf-8"))

        except Exception as e:
            print(f"Error en {self.nodo.nombre}: {e}", flush=True)

        finally:
            conexion.close()