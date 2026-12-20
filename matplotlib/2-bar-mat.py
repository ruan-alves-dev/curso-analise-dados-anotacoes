import matplotlib.pyplot as plt

fruits = ['Strawberry', 'Banana', 'Apple', 'Orange', 'Grapes']
counts = [50, 80, 65, 70, 90]
colors = ['#FF0000', '#FFFF00', '#00FF00', '#FFA500', '#800080']

plt.figure(figsize=(8, 5))
bars = plt.bar(fruits, counts, color=colors)

# Se quiser os textos em cima de cada barra:
plt.bar_label(bars, labels=['red', 'yellow', 'green', 'orange', 'purple'])

plt.ylabel('Counts')
plt.title('Fruit Counts')
plt.grid()
plt.show()