#1) Numeric data types

#int
a = 10
print(a)
print(type(a))

#flot
b = 9.3
print(b)
print(type(b))

#2) String
c = "Hello"
print(c)
print(type(c))

#3) List

d = [4, 6.6, "Hello"]
d.insert(4, 10)
d.append("World")
print(d[1:4]) # It prints values from index 1 to 3 (4-1)
print(d)
print(type(d))
d[4] = "WORLD"
del d[1]
print(d)

# 4) Tuple same as list but immutable

val = (1, 5.5, "Hello")

print(val)

# 5) Dictionary

dic = {1: "Hello", 2: "World", "a":123}
print(dic)
print(type(dic))
print(dic[1])
print(dic["a"])

# Create diction from empty dictionary

dict1 = {}

dict1["Firstname"] = "Adam"
dict1["Lastname"] = "Parker"
dict1["Gender"] = "Male"

print(dict1)

print(dict1["Gender"])