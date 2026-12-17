"""
2. Создать структуру данных сотрудников фирмы с 
    тремя сотрудниками или более. каждый сотрудник должен иметь:
        ФИО, 
        должность, 
        год рождения, 
        список навыков, 
        список детей с их именем и годом рождения. 
    
    Запросить ФИО сотрудника и вывести по нему информацию.
    
    ** задать вопрос о желании добавить сотрудника,
        если ответ да - добавить сотрудника через несколько input
        (после добавления сотрудника вывести всю структуру консоль)

"""

employees = {
    "Иванов Иван Иванович": {
        "position": "менеджер",
        "birth_year": 1985,
        "skills": ["общение", "планирование"],
        "children": [{"name": "Анна", "birth_year": 2012}],
    },
    "Петров Петр Петрович": {
        "position": "программист",
        "birth_year": 1990,
        "skills": ["Python", "работа в команде"],
        "children": [],
    },
    "Сидорова Мария Ивановна": {
        "position": "дизайнер",
        "birth_year": 1988,
        "skills": ["рисование", "внимание к деталям"],
        "children": [{"name": "Илья", "birth_year": 2015}],
    },
}

full_name = input("Введите ФИО сотрудника: ")

if full_name in employees:
    employee = employees[full_name]
    print("ФИО:", full_name)
    print("Должность:", employee["position"])
    print("Год рождения:", employee["birth_year"])
    print("Навыки:", employee["skills"])
    print("Дети:", employee["children"])
else:
    print("Сотрудник не найден.")

answer = input("Добавить сотрудника? Введите да или нет: ")

if answer == "да":
    new_name = input("Введите ФИО нового сотрудника: ")
    position = input("Введите должность: ")
    birth_year = int(input("Введите год рождения: "))
    skills = input("Введите навыки через запятую и пробел: ").split(", ")

    child_name = input("Введите имя ребёнка или '-' если детей нет: ")
    children = []
    if child_name != "-":
        child_year = int(input("Введите год рождения ребёнка: "))
        children.append({"name": child_name, "birth_year": child_year})

    employees[new_name] = {
        "position": position,
        "birth_year": birth_year,
        "skills": skills,
        "children": children,
    }

    print("Вся структура сотрудников:")
    print(employees)



