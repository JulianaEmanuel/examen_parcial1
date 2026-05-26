from common.nodo import NODO3
from common.reloj_lamport import RelojLamport


class Nodo3Grpc:
    def __init__(self):
        self.nodo = NODO3
        self.nombre = NODO3.nombre
        self.puerto = NODO3.puerto_grpc
        self.reloj = RelojLamport()

    def enviar_mensaje(self):
        return self.reloj.incrementar()

    def recibir_mensaje(self, tiempo_recibido):
        return self.reloj.actualizar(tiempo_recibido)

    def obtener_tiempo(self):
        return self.reloj.obtener_tiempo()

    def generar_mensaje(self, numero):
        return f"Mensaje gRPC #{numero} enviado desde {self.nombre}"