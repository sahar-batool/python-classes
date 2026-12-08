# branching in python

# try yourself
secret = 6
guess = int(input("guess a number: "))
print(guess == secret)

# try yourself
secret = 9
pick = int(input("Guess a number: "))
if(pick < secret):
    print("too low from secret")
elif(pick > secret):
    print("too high from a secret")
else:
    print("same as secret")



# finger exercise lecture 2
number = 8
if number > 0:
    print("positive number")
elif number < 0:
    print("negative number")
else:
    print("zero")