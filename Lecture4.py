# # You Try It 1:
# # Write code that loops a for loop over some range 
# # and prints how many even numbers are in that range. Try it with:
# range(5)
# range(10)
# range(2,9,3)
# range(-4,6,2)
# range(5,6)

# evens = 0
# for i in range(5):
#      if i % 2 == 0:
#          evens += 1
# print(evens)


# # You Try It 2:
# # Assume you are given a string of lowercase letters in variable s. 
# # Count how many unique letters there are in s. For example, if 
# # s = "abca" Then your code prints 3. 

# # your code here
# s='abca'
# seen = ""
# for char in s:
#     if char not in seen:
#         seen += char
# print(len(seen))



# # You Try It 3:
# # Hardcode a number as a secret number. Write a program that 
# # checks through all the numbers between 1 to 10 and prints the 
# # secret value. If it's not found, it doesn't print anything. 

# # your code here
# # one way
# secret = 6
# for i in range(1, 11):
#     if i == secret:
#         print("found")

# # another way
# secret = 6
# if secret in range(1, 11):
#     print("found")


# # You Try It 4:
# # Hardcode a number as a secret number. Write a program that 
# # checks through all the numbers between 1 to 10 and prints the 
# # secret value. If it's not found, prints that it didn't find it. 

# # your code here
# # one way
# secret = 7
# found_flag = False
# for i in range(1, 11):
#     if i == secret:
#         found_flag = True
#         print("found")
# if found_flag == False:
#     print("not found")


# finger assignment
# assume you have a varible name N and you need to find cube root of that variable if find print msg and if not show msg
i = 1
N = 8
while i**3 < N:
    i += 1
if i**3 == N:
    print(i)
else:
    print('error')

