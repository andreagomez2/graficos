import matplotlib.pyplot as plt
import random


# 1️ Gráfico de líneas - Temperaturas de la semana


dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
temperaturas = [22, 24, 23, 25, 26, 27, 24]

plt.figure()
plt.plot(dias, temperaturas)
plt.title("Temperaturas de la semana")
plt.xlabel("Días")
plt.ylabel("Temperatura (°C)")
plt.show()



