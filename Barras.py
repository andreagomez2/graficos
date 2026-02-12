import matplotlib.pyplot as plt
import random

# 3️ Gráfico de barras - Asistencia por curso
# -----------------------------

cursos = ["Programación", "Base de Datos", "Diseño Web", "Algoritmos"]
asistencia = [25, 20, 18, 22]

plt.figure()
plt.bar(cursos, asistencia)
plt.title("Asistencia por curso")
plt.xlabel("Cursos")
plt.ylabel("Cantidad de estudiantes")
plt.show()