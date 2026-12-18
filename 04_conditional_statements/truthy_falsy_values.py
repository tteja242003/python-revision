# 1
x = "0"
if x:
    print("truthy")
else:
    print("falsy")

# 2
items = []
if items:
    print("has items")
else:
    print("empty")

# 3
marks = 85
if marks >= 50:
    print("pass")
if marks >= 80:
    print("distinction")
else:
    print("no distinction")

# 4
x = 5
if x > 3:
    print("A")
    if x > 10:
        print("B")
else:
    print("C")

# 5
a = 0.1 + 0.2
if a == 0.3:
    print("equal")
else:
    print("not equal")

# 6
flag = True
print(flag and "" or "default")

# 7
if (n := len("hello")) > 3:
    print(n)

# 8
x = None
if x == False:
    print("A")
elif x is None:
    print("B")