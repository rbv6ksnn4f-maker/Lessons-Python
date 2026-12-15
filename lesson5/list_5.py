'''
Дан список ['samsung', 'lg', 'xerox', 'bosch'].
Удалить элемент 'xerox'. Добавить элемент 'indesit' на 2 место.
'''

brands = ['samsung', 'lg', 'xerox', 'bosch']
brands.remove('xerox')
brands.insert(1, 'indesit')

print(brands)

