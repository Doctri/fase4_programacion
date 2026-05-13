from excepciones import ReservaError
import logging

logging.basicConfig(
    filename="logs.txt",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class Reserva:

    def __init__(self, cliente, servicio, duracion):

        if duracion <= 0:
            raise ReservaError("Duración inválida")

        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.estado = "Pendiente"

    def confirmar(self):
        self.estado = "Confirmada"

    def cancelar(self):
        self.estado = "Cancelada"

    def procesar(self):

        try:

            costo = self.servicio.calcular_costo(self.duracion)

        except Exception as e:

            logging.error(f"Error procesando reserva: {e}")

            raise ReservaError(
                "No fue posible procesar la reserva"
            ) from e

        else:

            print("Reserva procesada correctamente")
            return costo

        finally:

            print("Finalizó el proceso")