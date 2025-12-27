import random

number = int(input("Gess the number between 1 and 50 : "))

guess = random.randint(1,50)
attempt = 1

while number != guess:
    if number > guess:
        attempt+=1
        number = int(input("Its too high try again : "))
    else:
        attempt+=1
        number = int(input("Number is too low. Try again! : "))

print("Congratulation you guessed the correct number:", guess, "in", attempt, "attempts")

        



