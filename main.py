print("------------------------------------------------------------------------------------------------------")
def game():
    import random # We will use the random module to generate random number

    n = random.randint(1, 100) # Use this command to generate random number

    a = -1
    guesses = 0
    while(a != n):
        
        guesses += 1
        
        a = int(input("Guess the Number: "))# Take the input of a number
        
        if(a == n):
            break

        elif (a > n):
            print("Incorrect,\n Try a lower number please.")# If big number then print try a lower number

        else:
            print("Incorrect,\n Try a higher number please.")# If small number then print try a bigger number


    print(f"Yay! You have guessed the number ({n}) correctly in {guesses} attempt..")
    
    print("--------------------------------------------------------------------------------------------------------")

game()