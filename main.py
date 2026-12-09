import argparse
from datetime import datetime

def log_error(error, message):
    with open("errors.log", "a", encoding="utf-8") as file:
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"[{date}] {type(error).__name__}:\n")
        file.write(f"{error}\n")
        file.write(f"Сообщение: {message}\n\n")

def calculate(a, b, operation):
    if operation == "+" or operation == "add":
        return a + b

    elif operation == "-" or operation == "subtract":
        return a - b

    elif operation == "*" or operation == "multiply":
        return a * b

    elif operation == "/" or operation == "divide":
        if b == 0:
            raise ZeroDivisionError("Деление на ноль")
        return a / b

    elif operation == "//":
        if b == 0:
            raise ZeroDivisionError("Деление на ноль")
        return a // b

    elif operation == "%":
        if b == 0:
            raise ZeroDivisionError("Деление на ноль")
        return a % b

    elif operation == "^":
        return a ** b

    else:
        raise ValueError("Неизвестная операция")

def interactive_mode():
    print("Консольный калькулятор")

    while True:
        try:
            a = float(input("Введите первое число: "))
            operation = input("Введите операцию (+, -, *, /, //, %, ^): ")
            b = float(input("Введите второе число: "))

            result = calculate(a, b, operation)
            print("Результат:", result)

        except ValueError as error:
            log_error(error, "Ошибка при вводе чисел или операции.")
            print("Ошибка:", error)

        except ZeroDivisionError as error:
            log_error(error, "Ошибка при выполнении деления.")
            print("Ошибка: деление на ноль!")

        except Exception as error:
            log_error(error, "Непредвиденная ошибка при вычислении.")
            print("Произошла ошибка:", error)

        while True:
            answer = input("Хотите выполнить ещё одну операцию? (да/нет): ")

            if answer == "да":
                break

            elif answer == "нет":
                print("Работа программы завершена.")
                return

            else:
                print("Ошибка: введите да или нет!")

def command_line_mode(args):
    try:
        if args.first is None or args.second is None or args.operation is None:
            raise ValueError("Необходимо указать два числа и операцию.")

        a = float(args.first)
        b = float(args.second)
        precision = int(args.precision)

        if precision < 0:
            raise ValueError("Точность не может быть отрицательной.")

        result = calculate(a, b, args.operation)

        print("Первое число:", a)
        print("Второе число:", b)
        print("Операция:", args.operation)
        print("Результат:", f"{result:.{precision}f}")

        if args.verbose:
            print("Подробная информация:")
            print("Первое число:", a)
            print("Второе число:", b)
            print("Выполненная операция:", args.operation)
            print("Количество знаков после запятой:", precision)

    except ValueError as error:
        log_error(error, "Ошибка при обработке аргументов командной строки.")
        print("Ошибка:", error)

    except ZeroDivisionError as error:
        log_error(error, "Ошибка при выполнении деления.")
        print("Ошибка: деление на ноль!")

    except Exception as error:
        log_error(error, "Непредвиденная ошибка при вычислении.")
        print("Произошла ошибка:", error)

parser = argparse.ArgumentParser(description="Консольный калькулятор")

parser.add_argument("first", nargs="?", help="Первое число")
parser.add_argument("second", nargs="?", help="Второе число")
parser.add_argument("--operation", help="Математическая операция")
parser.add_argument("--precision", default="2", help="Количество знаков после запятой")
parser.add_argument("--verbose", action="store_true", help="Подробная информация")

args = parser.parse_args()

if args.first is None and args.second is None and args.operation is None:
    interactive_mode()
else:
    command_line_mode(args)






