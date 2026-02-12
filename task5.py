fruits = {"apple": 4, "banana": 5, "citrone": 10}

operand = input("Що робимо зі словником? (Видалення елементу - del, додавання елементу - add, пошук елемента - found): ")

if operand == "add":
    newFruit = input("Новий фрукт: ")
    numFruit = int(input("Кількість нового фрукту: "))

    fruits[newFruit] = numFruit

    print(fruits)

elif operand == "found":
    elementSearch = input("Який фрукт шукаємо: ")

    if elementSearch in fruits:
        print(f"Кількість фруктів: ", fruits[elementSearch])
    elif elementSearch == 0:
        print(f"{elementSearch} немає в наявності, але є в списку")
    else:
        print(f"{elementSearch} немає в списку")

    print(fruits)        

elif operand == "del":    
    elementDelete = (input("Що видаляємо: "))
    fruits.pop(elementDelete)

    print(fruits)
else:
    print("Помилка! Спробуйте ще раз.")