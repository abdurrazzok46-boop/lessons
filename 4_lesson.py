# while - пока
# num1 = 10
# num2 = 15

# while num1 <= num2:
#     print(f"{num1} меньше чем {num2}")
#     num1 += 1


# time
# import time
# proc = 0
# while True:
#     if proc <= 100:
#         time.sleep(2)
#         print(f"Скачалось {proc}%")
#         proc += 10
#     else:
#         break

# random
# import random
# letters = "qwertyuiopasdfghjklzxcvbnm"
# password = ''




# for i in range(8):
#     ran = random.choice(letters)
#     password += ran

# print(password)

# set - set - множество - изменяемый
# [int, str, float, bool, tuple, list, dict] + set

# lst_1 = [10, 20, 30, 40]
# lst_2 = [30, 40, 50, 60]
# print(lst_1 + lst_2)
# print(set(lst_1 + lst_2))

# names = {"Nurbolot", "Erbol", "Islam", "Erbol"}
# print(names)
# # add - добавлять
# names.add("Sultan")
# print(names)

# # remove - удалить
# names.remove("Nurbolot")
# print(names)

# # pop - удаляет
# names.pop()
# print(names)

# # clear - очистить
# names.clear()
# print(names)


# frozenset - неизменяемый
# [int, str, float, bool, list, tuple, dict, set] + frozenset
# numbers = {1, 2, 3, 4, 4, 5}
# print(numbers, type(numbers))

# frzn = frozenset(numbers)
# print(frzn, type(frzn))


