# # Recall the approximation method code to find the square root
# x = 54321
# epsilon = 0.01
# num_guesses = 0
# guess = 0.0
# increment = 0.0001   # try it with 0.00001
# while abs(guess**2 - x) >= epsilon and guess**2 <= x:
#     # abs(guess**2 - x) >= epsilon finds a "good enough" answer
#     # guess**2 <= x ensures we stop looking when the guess becomes unreasonable
#     guess += increment
#     num_guesses += 1
# print(f'num_guesses = {num_guesses}')

# # this "if" is for the case when we stopped the loop due to an unreasonable guess
# if abs(guess**2 - x) >= epsilon:
#     print(f'Failed on square root of {x}')
#     print(f'Last guess was {guess}')
#     print(f'Last guess squared is {guess*guess}')
# # this "else" is for the case when we stopped the loop due to being within epsilon of x
# else:
#     print(f'{guess} is close to square root of {x}')


# ####################
# # EXAMPLE: fast square root using bisection search
# ####################

# x = 54321  # try 0.5
# epsilon = 0.01
# num_guesses = 0
# low = 0.0
# high = x
# guess = (high + low)/2

# while abs(guess**2 - x) >= epsilon:
#     # uncomment to see each step's guess, high, and low 
#     print(f'low = {str(low)} high = {str(high)} guess = {str(guess)}')
#     if guess**2 < x:   # guess too small , increase low
#         low = guess
#     else:              #guess too high, decrease high
#         high = guess
#     guess = (high + low)/2.0
#     num_guesses += 1
# print(f'num_guesses = {str(num_guesses)}')
# print(f'{str(guess)} is close to square root of {str(x)}')

# ####################################################


# ####################
# # Code for square root with all x values
# # The second code is better mainly because it fixes the search boundaries, making the algorithm work for numbers smaller than 1 as well as numbers greater than 1.
# ####################
# x = 0.5
# epsilon = 0.01
# if x >= 1:
#    low = 1.0
#    high = x
# else:
#    low = x
#    high = 1.0
# guess = (high + low)/2

# while abs(guess**2 - x) >= epsilon:
#    print(f'low = {str(low)} high {str(high)} guess = {str(guess)}')
#    if guess**2 < x:
#        low = guess
#    else:
#        high = guess
#    guess = (high + low)/2.0
# print(f'{str(guess)} is close to square root of {str(x)}')
# ####################################################################

# ####### Cube root for all cubes ############
# cube = -27
# neg = False
# if cube < 0:
#     neg = True
# cube = abs(cube)
# epsilon = 0.01
# low = 0
# high = cube
# guess = (high + low)/2.0
# while abs(guess**3 - cube) >= epsilon:
#     if guess**3 < cube :
#         low = guess
#     else:
#         high = guess
#     guess = (high + low)/2.0
# if neg == True:
#     guess = -guess
# print(f'{guess} is close to the cube root of {cube}')


# #######################
# # EXAMPLE: Newton-Raphson to find roots
# #####################
# epsilon = 0.01
# k = 24  # try 54321
# guess = k/2.0
# num_guesses = 0

# while abs(guess*guess - k) >= epsilon:
#     num_guesses += 1
#     guess = guess - (((guess**2) - k)/(2*guess))  # here newton raphson formula is new-guess = (old-guess) - (square of old-guess (-) 24 )/ (2(guess-old))
# print(f'num_guesses = {str(num_guesses)}')
# print(f'Square root of {str(k)} is about {str(guess)}')



# ################################################################
# # Write code to use bisection search to find the cube 
# # root of positive cubes to within some epsilon

# cube = 27
# epsilon = 0.01
# numGuesses = 0
# low = 0
# high = cube
# guess = (high + low)/2.0
# while abs(guess**3 - cube) >= epsilon:
#     if guess**3 < cube :
#         low = guess
#     else:
#         high = guess
#     guess = (high + low)/2.0
#     numGuesses += 1
# print('numGuesses =', numGuesses)
# print(guess, 'is close to the cube root of', cube)

################################################################
##################### Finger exercise 6 ########################
### Assume you are given an integer 0 <= N <= 1000. Write a piece of Python code that uses bisection search to guess N.###
N = 700
low = 0
high = 1001
guess = (high+low)//2
count = 1
while guess != N:
    if guess < N:
        low = guess
    elif guess > N:
        high = guess
    guess = (high+low)//2
    count += 1
print("count:",count)
print("answer:",guess)
    
