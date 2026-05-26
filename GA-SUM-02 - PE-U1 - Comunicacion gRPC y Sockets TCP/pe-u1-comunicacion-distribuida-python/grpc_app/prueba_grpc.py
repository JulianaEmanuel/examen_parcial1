import threading
import time
import csv
from pathlib import Path

from grpc_app.cliente_grpc import ClienteGrpc
from grpc_app.servidor_grpc import ServidorGrpc

from grpc_app.nodos.nodo1_grpc import Nodo1Grpc
from grpc_app.nodos.nodo2_grpc import Nodo2Grpc
from grpc_app.nodos.nodo3_grpc import Nodo3Grpc


def iniciar_servidor(nodo):
    servidor = ServidorGrpc(nodo=nodo)
    servidor.iniciar()


def guardar_resumen_csv(ruta_archivo, metodo, envios, latencia_promedio):
    with open(ruta_archivo, mode="w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(["metodo", "envios", "latencia_promedio_ms"])
        escritor.writerow([metodo, envios, round(latencia_promedio, 6)])


def ejecutar_prueba_grpc():
    nodo1 = Nodo1Grpc()
    nodo2 = Nodo2Grpc()
    nodo3 = Nodo3Grpc()

    base_dir = Path(__file__).resolve().parents[1]
    ruta_resultados = base_dir / "resultados" / "resultados_grpc.csv"

    servidores = [
        threading.Thread(target=iniciar_servidor, args=(nodo1,), daemon=True),
        threading.Thread(target=iniciar_servidor, args=(nodo2,), daemon=True),
        threading.Thread(target=iniciar_servidor, args=(nodo3,), daemon=True),
    ]

    for servidor in servidores:
        servidor.start()
        time.sleep(0.2)

    time.sleep(1)

    cliente_nodo1 = ClienteGrpc(nodo1)
    cliente_nodo2 = ClienteGrpc(nodo2)
    cliente_nodo3 = ClienteGrpc(nodo3)

    print("--- Ejecutando 20 intercambios gRPC entre 3 nodos ---")

    for i in range(1, 21):
        if i % 3 == 1:
            emisor = nodo1
            cliente = cliente_nodo1
            receptor = nodo2
        elif i % 3 == 2:
            emisor = nodo2
            cliente = cliente_nodo2
            receptor = nodo3
        else:
            emisor = nodo3
            cliente = cliente_nodo3
            receptor = nodo1

        contenido = f"Intercambio gRPC #{i} enviado desde {emisor.nombre}"

        respuesta, latencia_ms = cliente.enviar_mensaje(
            host="localhost",
            puerto=receptor.puerto,
            contenido=contenido,
            receptor=receptor.nombre
        )

        print(
            f"Intercambio {i}: "
            f"{emisor.nombre} -> {receptor.nombre} | "
            f"Respuesta={respuesta.contenido} | "
            f"Lamport={respuesta.tiempo_lamport} | "
            f"Latencia={latencia_ms:.4f} ms"
        )

    print("--- Calculando latencia promedio de 100 envíos gRPC ---")

    latencias = []

    for i in range(1, 101):
        if i % 3 == 1:
            emisor = nodo1
            cliente = cliente_nodo1
            receptor = nodo2
        elif i % 3 == 2:
            emisor = nodo2
            cliente = cliente_nodo2
            receptor = nodo3
        else:
            emisor = nodo3
            cliente = cliente_nodo3
            receptor = nodo1

        contenido = f"Envio gRPC #{i} para medicion de latencia"

        respuesta, latencia_ms = cliente.enviar_mensaje(
            host="localhost",
            puerto=receptor.puerto,
            contenido=contenido,
            receptor=receptor.nombre
        )

        latencias.append(latencia_ms)

    promedio = sum(latencias) / len(latencias)

    guardar_resumen_csv(
        ruta_archivo=ruta_resultados,
        metodo="gRPC",
        envios=100,
        latencia_promedio=promedio
    )

    print(f"Resultado guardado en: {ruta_resultados}")
    print(f"gRPC, 100 envíos, latencia promedio: {promedio:.6f} ms")


if __name__ == "__main__":
    ejecutar_prueba_grpc()