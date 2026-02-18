# Кортежи - Tuple - Не изменяемым типом данных
# 5 типа данных [unt, str, float, bool, list] + [tuple]

# names = ("Symyk", "Nurbolot", "Bakyt", "Symyk")
# print(names)

# # count - Считать
# print(names.count("Symyk"))

# # index - Найдет индекс атрибута
# print(names.index("Nurbolot"))

# lst = list(names)
# print(type(lst))
# lst[3] = "Sumaya"
# names = tuple(lst)
# print(names)

# Dictionary - словарь
#  str, int, float, bool, list, tuple + dict

# student = {
#     "Name" : "Symyk",
#     "Age" : 18
# }
# print(student)
# print(student["Name"])
# print(student.get("Age"))

# # setdefault - Добавить
# student.setdefault("Language", "Python")
# print(student)
# print(len(student))

# # pop - Удалять по ключу
# student.pop("Age")
# print(student)

# # del - Удалить
# del student["Name"]
# print(student)

# # update - Обновить
# student["Age"] = 19
# print(student)


# Циклы for и while
# for
# cars = ["BMW", "Toyota", "Mercedes"]
# print(cars)

# for car in cars:
#     print(car)

# range - Генерирует число

# for i in range(1, 101):
#     print(f"Hello {i}")

# word = "aaaaaaaaaoaaaaaaa"

# for i in word:
#     if i == "a":
#         print("Я А")
#     elif i == "o":
#         print("Я О")


