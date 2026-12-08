# program flow, control flow, loops

# while loop example,  you are lost in a forest go left or right, left is correct to got out
where = input("you are lost in forest, Go left or right?: ")
while where == "right":
    where = input("you are lost in forest, Go left or right?: ") 
print("You got out successfully!")

# control flow :while loop
n = 0
while n < 0:
    print(n)
    n = n + 1


factorial
x = 4
i = 1     #at the end i became 5 and f= 24 so program end here, and it prints 4 factorial is 24
factorial = 1
while i <= x:
    factorial *= 1
    i += 1
print(f'{x} factorial is {factorial}')

# for loop in python
for n in range(1,7,2): #start,stop,step similar as slicng in strings and here step means jumps during counting or executing
    print(n)

for j in range(1,4,2):
    print(j*2)

for me in range(4,0,-1):
    print("$"*me)



mySum = 0
start = 2
end = 5
for i in range(start,end+1):
    print("i=", i)
    mySum += i
print(mySum)



# finger exercise lecture3
N = 5
for i in range(N):
    print("hello world")