class RelojLamport:
    def __init__(self):
        self.tiempo = 0

    def incrementar(self):
        self.tiempo += 1
        return self.tiempo

    def actualizar(self, tiempo_recibido):
        self.tiempo = max(self.tiempo, tiempo_recibido) + 1
        return self.tiempo

    def obtener_tiempo(self):
        return self.tiempo