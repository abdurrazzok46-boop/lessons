# Условные конструкции и операторы
# if - elif - else

# num1 = 60
# num2 = 60

# if num1 > num2:
#     print(f"{num1} больше чем {num2}")
# elif num1 < num2:
#     print(f"{num1} меньше чем {num2}")
# else:
#     print("Они равны")


# num1 = int(input("Первое число: "))
# num2 = int(input("Второе число:"))
# operator = input("Выберите (+, -, *, /): ")

# if operator == "+":
#     print(num1 + num2)
# elif operator == "-":
#     print(num1 - num2)
# elif operator == "*":
#     print(num1 * num2)
# elif operator == "/":
#     print(num1 / num2)
# else:
#     print("Такого оператора нет!")


# age = int(input("Сколько вам лет? "))

# if age >= 18 and age <= 65:
#     print("Вы приняты")
# else:
#     print("Вы не приняты")

# if 18 <= age <= 65:
#     print("Вы приняты")
# else:
#     print("Вы не приняты")


# admin1 = "Nursultan"
# admin2 = "Bilal"
# name = input("Как вас зовут? ")

# if name == admin1 or name == admin2:
#     print("Доступ открыт")
# else:
#     print("Доступ закрыт")


# Списки - List - Изменяемый тип данных
# 4 типа данных [int, str, float, bool, list]

# names = ["Symyk, Nurbolot, Bakyt"]
# print(names)

# lst = ["Hello, 23, 5.72, True"]
# print(lst)

# it_comp = ["Meta", "Amazon", "Google"]
# print(it_comp)
# print(it_comp[2])
# print(it_comp[1][1:5])

# # append - Добавляет
# it_comp.append("Firefox")
# print(it_comp)

# # insert - Добавить по индексу
# it_comp.insert(3, "Space X")
# print(it_comp)

# # remove - Удалить
# it_comp.remove("Meta")
# print(it_comp)

# # pop - Удалить по индексу
# it_comp.pop(2)
# # del - Удалить массово
# del it_comp[1:4]
# print(it_comp)
# # update - Обновить
# it_comp[0] = "Yandex"
# print(it_comp)

