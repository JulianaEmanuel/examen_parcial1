from dataclasses import dataclass


@dataclass
class Mensaje:
    emisor: str
    receptor: str
    contenido: str
    tiempo_lamport: int

    def __str__(self):
        return (
            f"Mensaje(emisor={self.emisor}, "
            f"receptor={self.receptor}, "
            f"contenido={self.contenido}, "
            f"tiempo_lamport={self.tiempo_lamport})"
        )