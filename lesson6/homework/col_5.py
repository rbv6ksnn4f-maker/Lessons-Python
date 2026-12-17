"""
Запросить фразу 
    - вывести на экран количество уникальных символов
    - вывести на экран количество уникальных слов
    -* вывести символ который встречался чаще всего

"""

phrase = input("Введите фразу: ")

# Множество оставляет только неповторяющиеся элементы.
unique_symbols = set(phrase)
unique_words = set(phrase.split())

print("Количество уникальных символов:", len(unique_symbols))
print("Количество уникальных слов:", len(unique_words))

# Для каждого символа считаем, сколько раз он встретился в исходной фразе.
most_common_symbol = ""
max_count = 0

for symbol in unique_symbols:
    symbol_count = phrase.count(symbol)
    if symbol_count > max_count:
        most_common_symbol = symbol
        max_count = symbol_count

print("Чаще всего встречается символ:", most_common_symbol)
print("Количество его повторений:", max_count)


