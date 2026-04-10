print("Угадай число")

import random
number = random.randint(1, 100)
attempts = 0
while True:
    guess = int(input("Введите число от 1 до 100: "))
    attempts += 1
    if guess < number:
        print("Слишком маленькое число. Попробуйте снова.")
    elif guess > number:
        print("Слишком большое число. Попробуйте снова.")
    else:
        print(f"Поздравляем! Вы угадали число {number} за {attempts} попыток.")
        break
    #добавление сохранения попыток в файл
    with open("attempts.txt", "a") as file:    
        file.write(f"Число: {number}, Попытки: {attempts}\n")
    

