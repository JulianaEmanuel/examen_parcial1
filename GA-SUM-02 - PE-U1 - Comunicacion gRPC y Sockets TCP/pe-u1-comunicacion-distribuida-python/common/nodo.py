class Nodo:
    def __init__(self, nombre, puerto_tcp, puerto_grpc):
        self.nombre = nombre
        self.puerto_tcp = puerto_tcp
        self.puerto_grpc = puerto_grpc

    def get_nombre(self):
        return self.nombre

    def get_puerto_tcp(self):
        return self.puerto_tcp

    def get_puerto_grpc(self):
        return self.puerto_grpc

    def __str__(self):
        return (
            f"Nodo(nombre={self.nombre}, "
            f"puerto_tcp={self.puerto_tcp}, "
            f"puerto_grpc={self.puerto_grpc})"
        )


NODO1 = Nodo("Nodo1", 5000, 5000)
NODO2 = Nodo("Nodo2", 5001, 5001)
NODO3 = Nodo("Nodo3", 5002, 5002)

TODOS = [NODO1, NODO2, NODO3]