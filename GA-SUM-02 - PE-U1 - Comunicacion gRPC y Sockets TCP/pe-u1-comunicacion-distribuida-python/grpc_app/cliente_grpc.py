import time
import grpc

from grpc_app import servicio_pb2
from grpc_app import servicio_pb2_grpc


class ClienteGrpc:
    def __init__(self, nodo):
        self.nodo = nodo

    def enviar_mensaje(self, host, puerto, contenido, receptor):
        direccion = f"{host}:{puerto}"

        tiempo_inicio = time.perf_counter()

        with grpc.insecure_channel(direccion) as canal:
            stub = servicio_pb2_grpc.ComunicacionServiceStub(canal)

            tiempo_lamport = self.nodo.enviar_mensaje()

            request = servicio_pb2.MensajeRequest(
                emisor=self.nodo.nombre,
                receptor=receptor,
                contenido=contenido,
                tiempo_lamport=tiempo_lamport
            )

            respuesta = stub.EnviarMensaje(request)

        tiempo_fin = time.perf_counter()

        self.nodo.recibir_mensaje(respuesta.tiempo_lamport)

        latencia_ms = (tiempo_fin - tiempo_inicio) * 1000

        return respuesta, latencia_ms