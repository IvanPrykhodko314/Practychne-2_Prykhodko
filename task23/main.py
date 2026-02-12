from operations import add, subtract, multiply, divide
from input_handler import get_numbers

def calculator():
    while True:
        print("\nЛаскаво просимо до калькулятора! Чим можемо Вам допомогти?")
        print("1. Додавання")
        print("2. Віднімання")
        print("3. Множення")
        print("4. Ділення")
        print("5. Вихід")

        try:
            operand = int(input("Номер операції: "))
        except ValueError:
            print("Введіть коректний номер!")
            continue

        if operand == 5:
            print("Дякуємо за використання калькулятора! До побачення!")
            break

        numbers = get_numbers()

        if not numbers:
            print("Не введено жодного числа.")
            continue

        if operand == 1:
            print(f"Результат додавання: {add(numbers)}")

        elif operand == 2:
            print(f"Результат віднімання: {subtract(numbers)}")

        elif operand == 3:
            print(f"Результат множення: {multiply(numbers)}")

        elif operand == 4:
            try:
                print(f"Результат ділення: {divide(numbers)}")
            except ZeroDivisionError:
                print("Помилка: ділення на нуль!")

        else:
            print("Такої операції немає. Спробуйте ще раз.")

if __name__ == "__main__":
    calculator()
