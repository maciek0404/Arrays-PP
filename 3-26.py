import numpy as np
import matplotlib.pyplot as plt

# Zakres kątów w stopniach
degrees = np.arange(0, 361, 1)

# Zamiana stopni na radiany
radians = np.radians(degrees)

# Obliczenie wartości sinusa
y = np.sin(radians)

# Rysowanie wykresu
plt.plot(degrees, y)
plt.title("Wykres funkcji y = sin(x)")
plt.xlabel("Kąt (stopnie)")
plt.ylabel("sin(x)")
plt.grid(True)
plt.show()
