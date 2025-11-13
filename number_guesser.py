import random

top_range=input("Type a Number ")


if top_range.isdigit():
    top_range=int(top_range)

    if top_range<=0:
        print("Enter a number larger than 0")
        quit()
else:
    print("Please type a number next time ")
    quit()

random_number= random.randrange(0,top_range)
guesses=0

while True:
    guesses+=1
    userguess=input("Make a guess: ")
    if userguess.isdigit():
        userguess=int(userguess)
    else:
        (print("Please type a number next time. "))
        continue        
    if userguess == random_number:
        print("Thats the correct guess. ")
        break
    elif userguess > random_number:
        print("You guessed above the number. ")
    else:
        print("You gussed below the number. ")
        '''print("You got it wrong, please take another guess. ")'''
    
print("You took "+str(guesses)+" chances to get it right.")



