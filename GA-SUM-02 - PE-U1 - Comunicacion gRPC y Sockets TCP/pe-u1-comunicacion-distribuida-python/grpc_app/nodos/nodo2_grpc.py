from common.nodo import NODO2
from common.reloj_lamport import RelojLamport


class Nodo2Grpc:
    def __init__(self):
        self.nodo = NODO2
        self.nombre = NODO2.nombre
        self.puerto = NODO2.puerto_grpc
        self.reloj = RelojLamport()

    def enviar_mensaje(self):
        return self.reloj.incrementar()

    def recibir_mensaje(self, tiempo_recibido):
        return self.reloj.actualizar(tiempo_recibido)

    def obtener_tiempo(self):
        return self.reloj.obtener_tiempo()

    def generar_mensaje(self, numero):
        return f"Mensaje gRPC #{numero} enviado desde {self.nombre}"

    def generar_respuesta(self):
        return f"Mensaje recibido por {self.nombre}"