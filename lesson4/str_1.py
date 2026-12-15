'''
Программа должна запросить любую фразу и вывести на экран:
     - количество символов в данной фразе;
     - количество слов в данной фразе;
     - количество гласных в данной фразе.
 Нельзя использовать if и for.
'''

phrase = input("Введите фразу: ")
words = phrase.split()
vowels = "аеёиоуыэюяaeiou"

vowels_count = sum(map(lambda char: char.lower() in vowels, phrase))

print("Количество символов:", len(phrase))
print("Количество слов:", len(words))
print("Количество гласных:", vowels_count)

