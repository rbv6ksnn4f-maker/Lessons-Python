'''

**

Дана матрица:

matrix = [
    [1, 2, 3],
    [4, 5, 6], 
    [7, 8, 9]
]

1 -  Повернуть на 90° по часовой стрелке
    [[7, 4, 1],
     [8, 5, 2],
     [9, 6, 3]]
2 -  Повернуть на 90° против часовой стрелке
    [[3, 6, 9]
     [2, 5, 8]
     [1, 4, 7]]



'''

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

clockwise = [list(column) for column in zip(*matrix[::-1])]
counterclockwise = [list(column) for column in zip(*matrix)][::-1]

print("По часовой:", clockwise)
print("Против часовой:", counterclockwise)