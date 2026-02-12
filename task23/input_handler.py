def get_numbers():
    numbers = []
    i = 1
    while True:
        user_input = input(f"Введіть {i}-е число або 'stop' для завершення: ")
        if user_input.lower() == "stop":
            break
        try:
            num = float(user_input)
            numbers.append(num)
            i += 1
        except ValueError:
            print("Введіть коректне число!")

    return numbers
