from grpc_app import servicio_pb2
from grpc_app import servicio_pb2_grpc


class ComunicacionService(servicio_pb2_grpc.ComunicacionServiceServicer):
    def __init__(self, nodo):
        self.nodo = nodo

    def EnviarMensaje(self, request, context):
        tiempo_actualizado = self.nodo.recibir_mensaje(request.tiempo_lamport)

        return servicio_pb2.MensajeResponse(
            emisor=self.nodo.nombre,
            receptor=request.emisor,
            contenido=f"Mensaje recibido por {self.nodo.nombre}",
            tiempo_lamport=tiempo_actualizado
        )