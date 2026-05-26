from concurrent import futures
import grpc

from grpc_app.servicio_grpc import ComunicacionService
from grpc_app import servicio_pb2_grpc


class ServidorGrpc:
    def __init__(self, nodo, host="localhost"):
        self.nodo = nodo
        self.host = host
        self.puerto = nodo.puerto

    def iniciar(self):
        servidor = grpc.server(futures.ThreadPoolExecutor(max_workers=10))

        servicio_pb2_grpc.add_ComunicacionServiceServicer_to_server(
            ComunicacionService(self.nodo),
            servidor
        )

        direccion = f"{self.host}:{self.puerto}"
        servidor.add_insecure_port(direccion)
        servidor.start()

        print(f"{self.nodo.nombre} gRPC iniciado en {direccion}", flush=True)

        servidor.wait_for_termination()