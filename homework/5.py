'''
Запросить количество секунд. 
Вывести на экран время в формате ЧЧ:ММ:СС равное эти секундам.
Пример: 35457 -> 09:50:57
Сделать 2 варианта с форматной строкой и без.
'''

seconds_total = int(input("Введите количество секунд: "))

hours = seconds_total // 3600
minutes = (seconds_total % 3600) // 60
seconds = seconds_total % 60

print(f"С форматной строкой: {hours:02d}:{minutes:02d}:{seconds:02d}")
print("Без форматной строки: " + str(hours).zfill(2) + ":" + str(minutes).zfill(2) + ":" + str(seconds).zfill(2))

