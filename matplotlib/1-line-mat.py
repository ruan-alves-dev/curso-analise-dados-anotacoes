import matplotlib.pyplot as plt

meses = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
gastos = [2200, 2350, 2100, 2500, 2700, 3000, 3200, 3100, 2800, 2600, 2400, 2300]

plt.figure(figsize=(8, 5))

plt.xlabel('Meses')
plt.ylabel('Gastos (R$)')
plt.title('Gastos Mensais ao Longo do Ano')
plt.legend()
plt.grid(True)

plt.plot(
    meses,
    gastos,
    marker='o',
    color='pink',
    label='Gastos Mensais',
)

plt.show()