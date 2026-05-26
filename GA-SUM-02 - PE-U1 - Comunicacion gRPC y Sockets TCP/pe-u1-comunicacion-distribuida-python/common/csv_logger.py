import csv
import os
from datetime import datetime


class CsvLogger:
    def __init__(self, ruta_archivo):
        self.ruta_archivo = ruta_archivo
        self._crear_archivo_si_no_existe()

    def _crear_archivo_si_no_existe(self):
        carpeta = os.path.dirname(self.ruta_archivo)

        if carpeta and not os.path.exists(carpeta):
            os.makedirs(carpeta)

        if not os.path.exists(self.ruta_archivo):
            with open(self.ruta_archivo, mode="w", newline="", encoding="utf-8") as archivo:
                escritor = csv.writer(archivo)
                escritor.writerow([
                    "fecha_hora",
                    "protocolo",
                    "emisor",
                    "receptor",
                    "mensaje",
                    "tiempo_lamport",
                    "latencia_ms"
                ])

    def registrar(self, protocolo, emisor, receptor, mensaje, tiempo_lamport, latencia_ms):
        with open(self.ruta_archivo, mode="a", newline="", encoding="utf-8") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow([
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                protocolo,
                emisor,
                receptor,
                mensaje,
                tiempo_lamport,
                round(latencia_ms, 4)
            ])