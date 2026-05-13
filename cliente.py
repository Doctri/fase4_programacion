from excepciones import ClienteError

class Cliente:

    def __init__(self, nombre, correo):
        self.set_nombre(nombre)
        self.set_correo(correo)

    def set_nombre(self, nombre):

        if not nombre.strip():
            raise ClienteError("El nombre está vacío")

        self.__nombre = nombre

    def set_correo(self, correo):

        if "@" not in correo:
            raise ClienteError("Correo inválido")

        self.__correo = correo

    def get_nombre(self):
        return self.__nombre

    def get_correo(self):
        return self.__correo

    def mostrar(self):
        return f"{self.__nombre} - {self.__correo}"