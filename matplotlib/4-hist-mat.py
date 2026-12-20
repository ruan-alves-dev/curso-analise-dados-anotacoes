import matplotlib.pyplot as plt
import numpy as np

pontuacoes = np.random.randint(50,100, 100)

plt.figure(figsize=(8,5))
plt.hist(
    pontuacoes,
    bins=10,
    color="#c675b6",
    edgecolor="#308d46"
)
plt.xlabel='Pontuações'
plt.ylabel='Frequência'
plt.show()