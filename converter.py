print("Конвертер температуры")
print("1 - Цельсий в Фаренгейт")
print("2 - Фаренгейт в Цельсий")

mode = input("Выберите режим: ")
temperature = float(input("Введите температуру: "))

if mode == "1":
    result = temperature * 9 / 5 + 32
    print("Результат:", result, "F")
elif mode == "2":
    result = (temperature - 32) * 5 / 9
    print("Результат:", result, "C")
else:
    print("Неверный режим")
