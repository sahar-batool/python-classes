print("Even or Odd")
user_input = input("enter a number: ")
user_input_fmt = int(user_input)
print(type(user_input))
print(type(user_input_fmt))

reminder = user_input_fmt % 2

is_divisible_by_2 = reminder == 0
print("is divisible: ",is_divisible_by_2)


inputOne = int(input("enter no 1: "))
inputTwo = int(input("enter no 2: "))

result_1 = inputOne + inputTwo
result_2 = inputOne - inputTwo
result_3 = inputOne / inputTwo
result_4 = inputOne * inputTwo

print(result_1)
print(result_2)
print(result_3)
print(result_4)

x = 1
y = 2
print(x, y)
temp = x  # 1
x = y  
y = temp
print(x, y)

print("abc" == "Abc")





b = ":"
c = ")"
sl = b + c*3
print(sl)

f = "a"
g = "b"
h = "3"
sl = (f+g) *int(h)
print(sl)
len() is a function use to retrive the length of a string in the parenthesis



start stop step
s = "abc def hij"
print(s[3:len(s)-1])
print(s[4:0:-1])
print(s[6:3])

name = input("username: ")
print(name)
length = len(name)
last = length - 2
print(name[last])


num =input("input: ")
print(5*num)

ask = input("write verb:")
print("i can " + ask + " better than you")
print(5*ask)


x = int(input("what x to find the cube root of? "))
g = int(input("what guess to start with ? "))
print("current estimate cubed = ", g**3)
next_g = g - ((g**3-x) / 3*g**2)   # 1 -2
print('next guess to try = ', next_g)xx

