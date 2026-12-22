"""Проверяем типы четырех значений.
Измените значения ниже, чтобы проверить другие варианты.
"""

a1 = 1.5
a2 = "текст"
a3 = 7
a4 = 10

print("Все четыре значения — дробные числа:",
      isinstance(a1, float) and isinstance(a2, float)
      and isinstance(a3, float) and isinstance(a4, float))

print("Хотя бы одно значение — строка:",
      isinstance(a1, str) or isinstance(a2, str)
      or isinstance(a3, str) or isinstance(a4, str))

целая_пара = (type(a1) is int and type(a3) is int) \
    or (type(a2) is int and type(a4) is int) \
    or (type(a3) is int and type(a4) is int)
print("Одна из заданных пар — целые числа:", целая_пара)
