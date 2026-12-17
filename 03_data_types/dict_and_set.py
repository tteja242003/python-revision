d = {"name": "Teja", "age": 23}
d["city"] = "Hyd"
print(d)    #{"name": "Teja", "age": 23, "city":"Hyd"}

print(d["name"])    #"Teja"
print(d.get("salary"))      #none
print(d.get("salary", 0))   #0
print(len(d))       #3
print("age" in d)   #True
print(type({}))     #dict

s = {1, 2, 2, 3, 3}
print(s)    #{1,2,3}
print({1, 2, 3} & {2, 3, 4})    #{2,3}
print({1, 2, 3} - {2, 3, 4})    #{1}