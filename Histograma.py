import matplotlib.pyplot as plt
import random

# 2️ Histograma con 20 notas aleatorias
# -----------------------------

notas = [random.randint(1, 5) for _ in range(20)]

plt.figure()
plt.hist(notas)
plt.title("Histograma de 20 notas aleatorias")
plt.xlabel("Notas")
plt.ylabel("Frecuencia")
plt.show()