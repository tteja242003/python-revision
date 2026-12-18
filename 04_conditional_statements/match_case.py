# 1
day = 3
match day:
    case 1:
        print("Mon")
    case 2:
        print("Tue")
    case 3:
        print("Wed")    #wed
    case _:
        print("Other")

# 2
color = "green"
match color:
    case "red" | "orange":
        print("warm")   
    case "green" | "blue":
        print("cool")   #cool
    case _:
        print("unknown")

# 3
x = 10
match x:
    case 5:
        print("five")
    case 10:
        print("ten")    #ten
    case 10:
        print("again ten")

# 4
x = 99
match x:
    case 1:
        print("one")
    case 2:
        print("two")
print("end")    #end

# 5
n = 15
match n:
    case x if x < 0:
        print("negative")
    case x if x < 10:
        print("small")
    case _:
        print("big")    #big

# 6
point = (0, 5)
match point:
    case (0, 0):
        print("origin")
    case (0, y):
        print(f"on y-axis at {y}")  #on y-axis at 5
    case (x, 0):
        print(f"on x-axis at {x}")
    case _:
        print("elsewhere")

# 7
x = "1"
match x:
    case 1:
        print("int")
    case "1":
        print("str")    #str

# 8
cmd = {"action": "go", "dir": "north"}
match cmd:
    case {"action": "stop"}:
        print("stopping")
    case {"action": "go", "dir": d}:
        print("going", d)   #going north