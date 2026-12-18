# 1
x = 8
if x > 5:
    if x > 10:
        print("A")
    else:
        print("B")  #B
else:
    print("C")

# 2
age = 20
print("adult" if age >= 18 else "minor")    #adult

# 3
x = 3
if x == 1 or 2:
    print("yes")    #yes
else:
    print("no")

# 4
x = 3
if x in (1, 2):
    print("yes")
else:
    print("no") #no

# 5
x = 7
if 0 < x < 10:
    print("single digit")   #single digit

# 6
x = 0
if x != 0 and 10 / x > 2:
    print("big")
else:
    print("safe")   #safe

# 7
marks = 85
if marks >= 50:
    print("pass")
elif marks >= 80:
    print("distinction")    #pass

# 8
x = None
if x is None:
    print("empty")
if not x:
    print("falsy")  #falsy

# 9
a = 4
b = 9
bigger = a if a > b else b
print(bigger)   #9