print("Консольный калькулятор")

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