from abc import ABC, abstractmethod
from excepciones import ServicioError

class Servicio(ABC):

    def __init__(self, nombre, precio):

        if precio <= 0:
            raise ServicioError("Precio inválido")

        self.nombre = nombre
        self.precio = precio

    @abstractmethod
    def calcular_costo(self):
        pass

    @abstractmethod
    def descripcion(self):
        pass


class ReservaSala(Servicio):

    def calcular_costo(self, horas=1, impuesto=0):

        subtotal = self.precio * horas
        total = subtotal + (subtotal * impuesto)

        return total

    def descripcion(self):
        return f"Reserva de sala {self.nombre}"


class AlquilerEquipo(Servicio):

    def calcular_costo(self, dias=1, descuento=0):

        subtotal = self.precio * dias
        total = subtotal - descuento

        return total

    def descripcion(self):
        return f"Alquiler de equipo {self.nombre}"


class Asesoria(Servicio):

    def calcular_costo(self, sesiones=1):

        return self.precio * sesiones

    def descripcion(self):
        return f"Asesoría {self.nombre}"