import socket
import json
import time


class ClienteTCP:
    def __init__(self, nodo):
        self.nodo = nodo

    def enviar_mensaje(self, host, puerto, mensaje):
        cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        tiempo_inicio = time.perf_counter()

        cliente.connect((host, puerto))

        timestamp = self.nodo.enviar_mensaje()

        datos = {
            "sender": self.nodo.nombre,
            "timestamp": timestamp,
            "message": mensaje
        }

        cliente.send(json.dumps(datos).encode("utf-8"))

        respuesta = cliente.recv(1024).decode("utf-8")
        tiempo_fin = time.perf_counter()

        cliente.close()

        respuesta_json = json.loads(respuesta)

        self.nodo.recibir_mensaje(respuesta_json["timestamp"])

        latencia_ms = (tiempo_fin - tiempo_inicio) * 1000

        return respuesta_json, latencia_ms