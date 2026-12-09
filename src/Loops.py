#if loop
import math

greeting = "Goodbye"
print(greeting)
if greeting.__contains__("Good"):
    print("Confirmed")
else:
    print("Not Confirmed")

#For loop

obj = [2,4,6,8,0]
for i in obj:
    if i == 0:
        break
    print(i)
factorial = 1
for i in range(1,6):
    factorial = factorial * i
    print("{} {}".format("Factorial value is: ", factorial))
print(factorial)

#Program to print even numbers
for i in range(2,11,2):
    print(i)

#while loop
it=10
while it>=10:
    print(it)
    it = it - 1;
print(it)