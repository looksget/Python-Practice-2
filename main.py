print("Консольный калькулятор")

while True:
    try:
        a = float(input("Введите первое число: "))
        operation = input("Введите операцию (+, -, *, /, //, %, ^): ")
        b = float(input("Введите второе число: "))

        if operation == "+":
            result = a + b
            print("Результат:", result)

        elif operation == "-":
            result = a - b
            print("Результат:", result)

        elif operation == "*":
            result = a * b
            print("Результат:", result)

        elif operation == "/":
            if b == 0:
                print("Ошибка: деление на ноль!")
            else:
                result = a / b
                print("Результат:", result)

        elif operation == "//":
            if b == 0:
                print("Ошибка: деление на ноль!")
            else:
                result = a // b
                print("Результат:", result)

        elif operation == "%":
            if b == 0:
                print("Ошибка: деление на ноль!")
            else:
                result = a % b
                print("Результат:", result)

        elif operation == "^":
            result = a ** b
            print("Результат:", result)

        else:
            print("Ошибка: неизвестная операция!")

    except ValueError:
        print("Ошибка: необходимо вводить числа!")

    while True:
        answer = input("Хотите выполнить ещё одну операцию? (да/нет): ")

        if answer == "да":
            break

        elif answer == "нет":
            print("Работа программы завершена.")
            break

        else:
            print("Ошибка: введите да или нет!")

    if answer == "нет":
        break