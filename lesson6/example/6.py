# ============================================================
# КОЛЛЕКЦИИ PYTHON: list, tuple, dict, set, frozenset
# ============================================================
# list()      - списки (изменяемые, упорядоченные)
# tuple()     - кортежи (неизменяемые, «защищённый список»)
# dict()      - словари (пары ключ → значение)
# set()       - множества (уникальные элементы, без порядка)
# frozenset() - «защищённые» множества (неизменяемые)


# ============================================================
# КОРТЕЖИ (tuple)
# ============================================================
a = (12, 33, 155)
print(a, type(a))        # (12, 33, 155) <class 'tuple'>

BLUE = (0, 0, 255)       # цвет RGB - кортеж не меняется
pos = (244, 16)          # координаты x, y - тоже кортеж

# Ловушка: (212) - это НЕ кортеж, а просто число в скобках
b = (212)
print(b, type(b))        # 212 <class 'int'>

# Чтобы получить кортеж из одного элемента, нужна запятая:
b = (212,)
print(b, type(b), len(b))  # (212,) <class 'tuple'> 1

# Кортеж можно создать и без скобок:
a = 1, 2
a = 1, 2, 4, 99
print(a, type(a))        # (1, 2, 4, 99) <class 'tuple'>

# Преобразование списка в кортеж:
a = [1, 2, 3, 4]
b = tuple(a)
print(b)                 # (1, 2, 3, 4)

# Кортежи неизменяемы, но их можно «склеить» - получится НОВЫЙ кортеж:
a = (1, 2)
a = a + (3, 4)
print(a)                 # (1, 2, 3, 4)


# ============================================================
# СЛОВАРИ (dict)
# ============================================================
# key (ключи)   - только неизменяемые типы (str, int, tuple, ...)
# value (значения) - любые типы данных

l = [1, 2, 3]            # список - изменяемый, ключом быть НЕ может

d = {'one': 1, 2: 22, 3: 33}   # ключи могут быть разного типа

user1 = ['Vasya', 'Vasechkin', 33]   # список - просто позиции, без имён
user2 = {'name': 'Vasya', 'surname': 'Vasechkin', 'age': 33}   # словарь - по ключам

print(user2['age'])      # 33 - доступ по ключу
user2['age'] = 44        # изменить значение
print(user2['age'])      # 44
user2['email'] = 'qqq@lll.com'   # новый элемент - просто присвоить
print(user2)             # {'name': 'Vasya', 'surname': 'Vasechkin', 'age': 44, 'email': 'qqq@lll.com'}

# ------------------- Создание словарей -------------------
d = {}
d = dict()

a = {"a": 11, "b": 22, "c": "Hello"}
b = dict(a=11, b=22, c='Hello')      # через именованные аргументы
c = dict(**a)                        # распаковка словаря
print(a, b, c, sep='\n')
# {'a': 11, 'b': 22, 'c': 'Hello'}
# {'a': 11, 'b': 22, 'c': 'Hello'}
# {'a': 11, 'b': 22, 'c': 'Hello'}

# Из списка парных кортежей:
sp = [("key1", "value1"), ("key2", "value2")]
c = dict(sp)
print(c)                 # {'key1': 'value1', 'key2': 'value2'}

print('--------')

# fromkeys - создать словарь с одинаковым значением для всех ключей:
d1 = dict.fromkeys(["key1", "key2"], "value")
d2 = dict.fromkeys(["key1", "key2"])   # без значения → None
print(d1, d2, sep='\n')
# {'key1': 'value', 'key2': 'value'}
# {'key1': None, 'key2': None}

# ------------------------------------------------
# Вложенные структуры: словарь внутри словаря, список внутри словаря
# ------------------------------------------------
user = {'name': 'Vasya',
        'surname': 'Vasechkin',
        'age': 33,
        'phones': ["11111", '22222'],
        'phones2': {
            'mts': '1111111',
            'vvel': '222222',
        },
        }

print(user['name'])              # Vasya
print(user['phones'])            # ['11111', '22222']
print(user['phones'][0])         # 11111 - первый телефон из списка
print(user['phones2']['mts'])    # 1111111 - вложенный словарь

print('name' in user)            # True - проверка наличия ключа

# Словарь из словарей:
users = {}
users['user1'] = user
users['user2'] = user
users['user3'] = user

import pprint
pprint.pprint(users)             # красиво печатает вложенную структуру
# pprint.pprint(users) выведет:
# {'user1': {'age': 33,
#            'name': 'Vasya',
#            'phones': ['11111', '22222'],
#            'phones2': {'mts': '1111111', 'vvel': '222222'},
#            'surname': 'Vasechkin'},
#  'user2': {...},
#  'user3': {...}}

# __import__('pprint').pprint(users)   # тот же импорт, но без создания имени pprint

# print(users[0])   # Ошибка! По индексу нельзя - только по ключу

print(users['user1']['age'])     # 33 - идём по ключам: user1 → age

# Список словарей:
users2 = [
    {'name': 'Vasya1', 'surname': 'Vasechkin', 'age': 33},
    {'name': 'Vasya2', 'surname': 'Vasechkin', 'age': 33},
    {'name': 'Vasya3', 'surname': 'Vasechkin', 'age': 33},
    {'name': 'Vasya4', 'surname': 'Vasechkin', 'age': 33},
    {'name': 'Vasya5', 'surname': 'Vasechkin', 'age': 33},
    {'name': 'Vasya', 'surname': 'Vasechkin', 'age': 33,
     'phones': ["11111", '22222'],
     'phones2': {
         'mts': '1111111',
         'vvel': '222222',
     }
     }
]

pprint.pprint(users2)            # печатает весь список словарей красиво
print(users2[1])                 # {'name': 'Vasya2', 'surname': 'Vasechkin', 'age': 33}
print(users2[1]['age'])          # 33 - сначала индекс списка, потом ключ


# ============================================================
# МЕТОДЫ СЛОВАРЯ
# ============================================================
user = {'name': 'Vasya', 'surname': 'Vasechkin', 'age': 33}

# user.clear()       # очистить словарь
# user.copy()        # поверхностная копия
# user.fromkeys()    # см. выше

# print(user['email'])   # KeyError! Если ключа нет - ошибка

# get - безопасный доступ: вернёт None, если ключа нет
print(user.get('email'))          # None
print(user.get('email', 'нет'))   # нет - значение по умолчанию
print(user.get('age', 'нет'))     # 33 - ключ есть, вернётся значение

# ---
print(user.keys())                # dict_keys(['name', 'surname', 'age'])
print(*user.keys())               # name surname age - распаковка в print
print(list(user.keys()))          # ['name', 'surname', 'age'] - можно в список

print(user.values())              # dict_values(['Vasya', 'Vasechkin', 33])

print(user.items())               # dict_items([('name', 'Vasya'), ...])
print(list(user.items()))         # [('name', 'Vasya'), ('surname', 'Vasechkin'), ('age', 33)]

# pop - удалить по ключу и вернуть значение:
a = user.pop('age')
print(user)                       # {'name': 'Vasya', 'surname': 'Vasechkin'}
print(a)                          # 33

# popitem - удалить и вернуть последнюю пару (ключ, значение):
user.popitem()                    # удаляет ('surname', 'Vasechkin')
print(user)                       # {'name': 'Vasya'}

# del - удалить по ключу:
del user['name']
print(user)                       # {}

# user.setdefault(key[, default]) - вернуть значение, а если ключа нет - создать с default

# Объединение словарей:
d1 = {1: 11, 2: 22}
d2 = {3: 33, 4: 44}

d1.update(d2)                     # меняет d1 на месте
print(d1)                         # {1: 11, 2: 22, 3: 33, 4: 44}

d3 = d1 | d2                      # создаёт НОВЫЙ словарь (Python 3.9+)
print(d3)                         # {1: 11, 2: 22, 3: 33, 4: 44}


# ============================================================
# МНОЖЕСТВА (set)
# ============================================================
# Множество - уникальные элементы, без порядка и без индексов

a = {1, 2, 3, 4, 5, 2, 5, 9, 1}   # дубликаты исчезают
print(a, type(a))                 # {1, 2, 3, 4, 5, 9} <class 'set'>

b = [1, 2, 3, 4, 5, 2, 5, 9, 1]
a = set(b)                        # из списка
print(b)                          # [1, 2, 3, 4, 5, 2, 5, 9, 1] - список не изменился
print(a)                          # {1, 2, 3, 4, 5, 9}

b = {1: 11, 2: 22}
a = set(b)                        # из словаря - берутся только ключи
print(a)                          # {1, 2}

a = set('Hello python')           # из строки - уникальные символы
print(a)                          # {'H', 'e', 'l', 'o', ' ', 'p', 'y', 't', 'h', 'n'}
# (порядок случаен - множество не упорядочено)

b = frozenset(a)                  # «замороженное» множество - неизменяемое
print(b, type(b))                 # frozenset({'H', 'e', 'l', ...}) <class 'frozenset'>


# ============================================================
# ОПЕРАЦИИ НАД МНОЖЕСТВАМИ
# ============================================================
a = {8, 3, 1, 5}
# b = {6, 7, 8, 3}
b = {8, 1, 3}


print("-" * 30)                   # ----------------------------------

# Включает ли set другой set
print(a.issubset(b))              # False - все ли элементы a есть в b? Нет (5 нет в b)
print(a <= b)                     # False - то же самое

print(a.issuperset(b))            # True - все ли элементы b есть в a? Да
print(a >= b)                     # True - то же самое

# Объединение и пересечение
print(a | b)                      # {1, 3, 5, 8} - объединить
print(a.union(b))                 # {1, 3, 5, 8} - то же самое

print(a.intersection(b))          # {1, 3, 8} - только общие
print(a & b)                      # {1, 3, 8}

print(a.difference(b))            # {5} - есть только в первом
print(a - b)                      # {5} - то же самое
print(b - a)                      # пусто - в 'b' нет элемента которого бы не было в 'a'

print(a.symmetric_difference(b))  # {5} - есть только в одном из двух, но не в обоих
print(a ^ b)                      # {5} - то же самое
print(b ^ a)                      # {5} 