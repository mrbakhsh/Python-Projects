import random

random.seed(42)
rand_number = random.randint(1,100)
max_attempts = 7

print('Welcome to the number guessing game!\n')
print(f'Guess a number between 1 and 100. You have {max_attempts} attempts.\n')


for i in range(max_attempts):
    
    while True:
        try:
            number = int(input("Enter a number: "))
            
            if number < 1 or number > 100:
                print("Invalid number. Try again.\n")
            else:
                break
                
        except ValueErros:
            print('Invalid input. Please enter an integer.')
            
    remaining_attempts = max_attempts - i - 1

    if number < rand_number:
        print(f'Too Low. {remaining_attempts} attempts remaining.\n')
    elif number > rand_number:
        print(f'Too High. {remaining_attempts} attempts remaining.\n')
    else:
        print('Congratulations! You win!\n')
        break

else:
    print(f"Game over! The correct number was {rand_number}.")
