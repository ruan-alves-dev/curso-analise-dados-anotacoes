import matplotlib.pyplot as plt
import numpy as np

x = np.arange(1, 6)
y1 = np.array([3, 5, 9, 7, 3])
y2 = np.array([1, 6, 2, 8, 4])

fig, ax = plt.subplots(2, 1, figsize=(8, 8), sharex=True)

ax[0].bar(x, y1, color='pink')
ax[0].set_title('Gráfico de Barra')
ax[0].set_ylabel('Valor y1')

ax[1].plot(x, y2, marker='o', linestyle='-', color='purple')
ax[1].set_title('Gráfico de linha')
ax[1].set_ylabel('Valor y2')
ax[1].set_xlabel('x')

plt.tight_layout()
plt.show()