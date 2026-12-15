'''
Дан список:
['hello', 'python', 'интерпретатор', 'pep8', '123']
Вернуть список с количеством символов каждого элемента.
'''

items = ['hello', 'python', 'интерпретатор', 'pep8', '123']
lengths = list(map(len, items))

print(lengths)

