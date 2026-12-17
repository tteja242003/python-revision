a = [1, 2, 3]
b = a
b.append(4)
print(a)   # [1, 2, 3, 4]  (a changed too!)


a = [10, 20, 30]
a.append(40)
print(a)    #[10, 20, 30, 40]

a.insert(1, 15)
print(a)    #[10, 15, 20, 30, 40]

a.remove(20)
print(a)    #[10, 15,  30, 40]

print(a.pop())
print(a)    #40 -> a = [10, 15, 30]

print(a[-1])    #30
print(a[::-1]) #[30, 15, 10]

t = (1, 2, 3)
print(type((5)))    #int
print(type((5,)))   #tuple
t[0] = 9    #error