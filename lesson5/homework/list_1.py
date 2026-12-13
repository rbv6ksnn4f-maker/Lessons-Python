'''
Дан произвольный список. Вывести на экран в обратном порядке.
Задачу решить двумя способами.
'''

items = [10, 20, 30, 40, 50]

print(items[::-1])

reversed_items = items.copy()
reversed_items.reverse()
print(reversed_items)

