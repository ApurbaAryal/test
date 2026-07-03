print("guess a number from 1 to 50: ")
secret_number = random.randiant(1, 50)
guess = 0
while guess != secret_number:
    guess = int(input("Enter guess:  "))
    print(" You win!")