from cliente import Cliente
from servicio import ReservaSala, AlquilerEquipo, Asesoria
from reserva import Reserva
import logging

# CONFIGURACION DEL LOG
logging.basicConfig(
    filename="logs.txt",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

print("\nSISTEMA SOFTWARE FJ\n")

# =========================
# OPERACION 1
# CLIENTE Y RESERVA VALIDOS
# =========================

try:

    cliente1 = Cliente("Daniel", "daniel@gmail.com")

    servicio1 = ReservaSala("Sala VIP", 50000)

    reserva1 = Reserva(cliente1, servicio1, 2)

    reserva1.confirmar()

    print(cliente1.mostrar())
    print(servicio1.descripcion())

    print("Costo:",
          reserva1.procesar())

    print("Estado:",
          reserva1.estado)

except Exception as e:

    logging.error(e)

    print("Error:", e)

# =========================
# OPERACION 2
# NOMBRE VACIO
# =========================

try:

    cliente2 = Cliente("", "correo@gmail.com")

except Exception as e:

    logging.error(e)

    print("Error:", e)

# =========================
# OPERACION 3
# CORREO INVALIDO
# =========================

try:

    cliente3 = Cliente("Laura", "laura.com")

except Exception as e:

    logging.error(e)

    print("Error:", e)

# =========================
# OPERACION 4
# PRECIO INVALIDO
# =========================

try:

    servicio2 = AlquilerEquipo("Computador", -5000)

except Exception as e:

    logging.error(e)

    print("Error:", e)

# =========================
# OPERACION 5
# ASESORIA VALIDA
# =========================

try:

    cliente4 = Cliente("Carlos", "carlos@gmail.com")

    servicio3 = Asesoria("Python", 80000)

    reserva2 = Reserva(cliente4, servicio3, 3)

    reserva2.confirmar()

    print(cliente4.mostrar())

    print(servicio3.descripcion())

    print("Costo:",
          reserva2.procesar())

except Exception as e:

    logging.error(e)

    print("Error:", e)

# =========================
# OPERACION 6
# DURACION INVALIDA
# =========================

try:

    reserva_error = Reserva(cliente4, servicio3, -1)

except Exception as e:

    logging.error(e)

    print("Error:", e)

# =========================
# OPERACION 7
# RESERVA CANCELADA
# =========================

try:

    cliente5 = Cliente("Ana", "ana@gmail.com")

    servicio4 = ReservaSala("Sala Ejecutiva", 100000)

    reserva3 = Reserva(cliente5, servicio4, 1)

    reserva3.cancelar()

    print("Estado:",
          reserva3.estado)

except Exception as e:

    logging.error(e)

    print("Error:", e)

# =========================
# OPERACION 8
# ALQUILER VALIDO
# =========================

try:

    cliente6 = Cliente("Pedro", "pedro@gmail.com")

    servicio5 = AlquilerEquipo("VideoBeam", 25000)

    reserva4 = Reserva(cliente6, servicio5, 2)

    print(cliente6.mostrar())

    print(servicio5.descripcion())

    print("Costo:",
          reserva4.procesar())

except Exception as e:

    logging.error(e)

    print("Error:", e)

# =========================
# OPERACION 9
# SERVICIO VALIDO
# =========================

try:

    servicio6 = Asesoria("Inteligencia Artificial", 120000)

    print(servicio6.descripcion())

except Exception as e:

    logging.error(e)

    print("Error:", e)

# =========================
# OPERACION 10
# RESERVA FINAL
# =========================

try:

    cliente7 = Cliente("Maria", "maria@gmail.com")

    servicio7 = ReservaSala("Sala Normal", 30000)

    reserva5 = Reserva(cliente7, servicio7, 4)

    reserva5.confirmar()

    print(cliente7.mostrar())

    print(servicio7.descripcion())

    print("Costo:",
          reserva5.procesar())

except Exception as e:

    logging.error(e)

    print("Error:", e)

print("\nSISTEMA EJECUTADO CORRECTAMENTE")