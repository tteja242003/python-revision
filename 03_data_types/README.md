# Python Data Types

## What is a data type?
-- A data type tells Python what kind of value a variable is storing.

## How to check the type?
-- Use the `type()` function.

example :
```python
print(type(10))
print(type("hello"))
```
output :
```
<class 'int'>
<class 'str'>
```

## Dynamic typing
-- Python decides the type from the value. You do not need to write the type.
-- The same variable can hold a different type later.

example :
```python
x = 10
print(type(x))
x = "hi"
print(type(x))
```
output :
```
<class 'int'>
<class 'str'>
```

---

## Primitive vs Non-Primitive

| | Primitive | Non-Primitive |
|---|-----------|---------------|
| Meaning | Holds one single value | Holds many values together |
| Python types | `int`, `float`, `bool`, `str`, `None` | `list`, `tuple`, `dict`, `set` |
| Real life | One egg | Egg tray |
| Example | `x = 10` | `x = [10, 20, 30]` |

tip : ask "Can I put things inside it?" If no, it is primitive. If yes, it is non-primitive.

note : a string has many letters, but we still call it primitive because we treat the whole text as one value.

---

## 1. Basic Data Types

| Type | Meaning | Example |
|------|---------|---------|
| `int` | Whole number | `10`, `-5`, `0` |
| `float` | Decimal number | `3.14`, `10.0` |
| `bool` | True or False | `True`, `False` |
| `str` | Text | `"hello"`, `'a'` |
| `NoneType` | No value | `None` |

rules :
1. Quotes make a string. `"10"` is a `str`, not an `int`.
2. `bool` works like a number. `True` is `1` and `False` is `0`, so `True + True` gives `2`.
3. `/` always gives a float. `10 / 2` gives `5.0`.
4. Floats can be slightly inexact. `0.1 + 0.2` gives `0.30000000000000004`.
5. `int(3.9)` cuts the decimal and gives `3`. It does not round.
6. `bool()` gives `False` for `0`, `""`, `None`, `[]`. Anything else is `True`, even the string `"False"`.

example :
```python
print(type(10))
print(type(10.0))
print(type("10"))
print(type(None))
print(True + True)
print(int("42") + 1)
print(int(3.9))
print(bool("False"))
print(type(10 / 2))
print(0.1 + 0.2 == 0.3)
```
output :
```
<class 'int'>
<class 'float'>
<class 'str'>
<class 'NoneType'>
2
43
3
True
<class 'float'>
False
```

---

## 2. String (str)
-- A string is text inside quotes. It is a sequence of characters, and each character has an index.

```
 p  y  t  h  o  n
 0  1  2  3  4  5      (forward index)
-6 -5 -4 -3 -2 -1      (backward index)
```

### Indexing and slicing (s = "python")

| Code | Meaning | Result |
|------|---------|--------|
| `s[0]` | First character | `p` |
| `s[-1]` | Last character | `n` |
| `s[1:4]` | Index 1 up to (not including) 4 | `yth` |
| `s[:2]` | From the start up to index 2 | `py` |
| `s[2:]` | From index 2 to the end | `thon` |
| `s[::-1]` | Reverse the string | `nohtyp` |

### Common methods

| Method | Meaning | Example | Result |
|--------|---------|---------|--------|
| `len(s)` | Number of characters | `len("hi")` | `2` |
| `.upper()` | All capital letters | `"hi".upper()` | `"HI"` |
| `.lower()` | All small letters | `"HI".lower()` | `"hi"` |
| `.strip()` | Remove spaces at both ends | `" hi ".strip()` | `"hi"` |
| `.split(",")` | Break into a list | `"a,b".split(",")` | `['a', 'b']` |
| `.replace(a, b)` | Replace text | `"cat".replace("c", "b")` | `"bat"` |
| `.find(x)` | Index of first match (`-1` if none) | `"hello".find("l")` | `2` |

other useful things :
1. `+` joins strings. `"Hi " + "Teja"` gives `"Hi Teja"`.
2. `*` repeats strings. `"hi" * 3` gives `"hihihi"`.
3. f-string puts values inside text: `f"My age is {age}"`.

rules :
1. Strings are immutable. `s[0] = "P"` gives a `TypeError`. Make a new string instead: `s = "P" + s[1:]`.
2. Methods do not change the original string. Save the result: `s = s.upper()`.
3. Slicing never gives an error for a big range. `"hi"[0:100]` gives `"hi"`.
4. You cannot join a string and a number. `"age " + 23` gives a `TypeError`. Use `"age " + str(23)`.

example :
```python
s = "python"
print(s[0])
print(s[-1])
print(s[1:4])
print(s[::-1])
print(len(s))
print("a,b,c".split(","))
print("hi" * 3)
print("  hello  ".strip())
```
output :
```
p
n
yth
nohtyp
6
['a', 'b', 'c']
hihihi
hello
```

---

## 3. List
-- A list holds many values in order. It is written with `[ ]`. A list can be changed.

example :
```python
a = [10, 20, 30]
```

### List methods (a = [1, 2, 3])

| Method | Meaning | Example | a becomes |
|--------|---------|---------|-----------|
| `.append(x)` | Add at the end | `a.append(4)` | `[1, 2, 3, 4]` |
| `.insert(i, x)` | Add at index i | `a.insert(0, 9)` | `[9, 1, 2, 3]` |
| `.remove(x)` | Remove first matching value | `a.remove(2)` | `[1, 3]` |
| `.pop()` | Remove and return the last item | `a.pop()` | `[1, 2]` |
| `.sort()` | Sort in place | `[3, 1, 2].sort()` | `[1, 2, 3]` |
| `.reverse()` | Reverse in place | `a.reverse()` | `[3, 2, 1]` |
| `.index(x)` | Index of the first match | `a.index(3)` | gives `2` |
| `.count(x)` | How many times x appears | `[1, 1, 2].count(1)` | gives `2` |

other useful things :
1. Indexing and slicing work like strings: `a[0]`, `a[-1]`, `a[1:3]`.
2. `len(a)` gives the number of items.
3. `+` joins lists. `[1, 2] + [3]` gives `[1, 2, 3]`.
4. `*` repeats. `[0] * 3` gives `[0, 0, 0]`.
5. A list can hold different types: `[1, "hi", True, [2, 3]]`.

rules :
1. `.insert()` adds a value. It does not replace anything.
2. `.remove(x)` removes the value `x`, not the index.
3. `.append()`, `.sort()`, `.reverse()` and `.remove()` return `None`. Do not write `a = a.sort()`. Use `a.sort()`, or `sorted(a)` to get a new list.
4. Copy trap: `b = a` does not make a copy. Both names point to the same list. Use `b = a.copy()` or `b = a[:]`.

copy trap example :
```python
a = [1, 2, 3]
b = a
b.append(4)
print(a)
```
output :
```
[1, 2, 3, 4]
```

example :
```python
a = [10, 20, 30]
a.append(40)
print(a)
a.insert(1, 15)
print(a)
a.remove(20)
print(a)
print(a.pop())
print(a)
print(a[-1])
print(a[::-1])
```
output :
```
[10, 20, 30, 40]
[10, 15, 20, 30, 40]
[10, 15, 30, 40]
40
[10, 15, 30]
30
[30, 15, 10]
```

tip : when code changes a list many times, write the list after every line. It stops one mistake from carrying to the next lines.

---

## 4. Tuple
-- A tuple is like a list, but it cannot be changed. It is written with `( )`.

| | List | Tuple |
|---|------|-------|
| Brackets | `[ ]` | `( )` |
| Example | `[1, 2, 3]` | `(1, 2, 3)` |
| Can change? | Yes (mutable) | No (immutable) |
| Ordered (has index)? | Yes | Yes |
| Allows duplicates? | Yes | Yes |

rules :
1. A one-item tuple needs a comma. `(5,)` is a tuple, but `(5)` is just the number `5`.
2. `t[0] = 9` gives a `TypeError`.
3. If a tuple holds a list, that inner list can still change.
4. Use tuples for values that should not change, like `(latitude, longitude)`.

example :
```python
t = (1, 2, 3)
print(type((5)))
print(type((5,)))
t[0] = 9
```
output :
```
<class 'int'>
<class 'tuple'>
TypeError: 'tuple' object does not support item assignment
```

---

## 5. Dictionary (dict)
-- A dictionary stores key and value pairs. You find a value by its key, not by an index. It is written with `{ }`.

example :
```python
student = {"name": "Teja", "age": 23}
```

| Code | Meaning | Result |
|------|---------|--------|
| `student["name"]` | Get value by key | `"Teja"` |
| `student.get("city")` | Get value, `None` if the key is missing | `None` |
| `student.get("city", "NA")` | Same, with a default value | `"NA"` |
| `student["city"] = "Hyd"` | Add a new pair (or change an old one) | pair added |
| `student.pop("age")` | Remove the key and return its value | `23` |
| `student.keys()` | All keys | `dict_keys(['name', 'age'])` |
| `student.values()` | All values | `dict_values(['Teja', 23])` |
| `student.items()` | All key and value pairs | `dict_items([('name', 'Teja'), ('age', 23)])` |
| `len(student)` | Number of pairs | `2` |

rules :
1. Keys must be unique. A repeated key keeps the last value: `{"a": 1, "a": 2}` gives `{"a": 2}`.
2. Keys must be immutable (string, number, tuple). A list cannot be a key.
3. `student["city"]` on a missing key gives a `KeyError`. `.get()` does not.
4. `in` checks keys, not values.
5. Dictionaries keep the order in which items were added.

example :
```python
d = {"name": "Teja", "age": 23}
d["city"] = "Hyd"
print(d)
print(d["name"])
print(d.get("salary"))
print(d.get("salary", 0))
print(len(d))
print("age" in d)
print(type({}))
```
output :
```
{'name': 'Teja', 'age': 23, 'city': 'Hyd'}
Teja
None
0
3
True
<class 'dict'>
```

---

## 6. Set
-- A set is a collection of unique values. It has no index. It is written with `{ }`.

example :
```python
colors = {"red", "green", "blue"}
```

| Code | Meaning | Example | Result |
|------|---------|---------|--------|
| `.add(x)` | Add a value | `s.add(4)` | adds 4 |
| `.remove(x)` | Remove (error if missing) | `s.remove(4)` | removes 4 |
| `.discard(x)` | Remove (no error if missing) | `s.discard(9)` | no error |
| `a \| b` | Union (everything) | `{1, 2} \| {2, 3}` | `{1, 2, 3}` |
| `a & b` | Intersection (common values) | `{1, 2} & {2, 3}` | `{2}` |
| `a - b` | Difference (in a, not in b) | `{1, 2} - {2, 3}` | `{1}` |

rules :
1. Duplicates are removed automatically. `{1, 2, 2, 3}` gives `{1, 2, 3}`.
2. No index, so `s[0]` gives an error.
3. An empty `{}` is a dictionary, not a set. For an empty set, use `set()`.
4. Order is not fixed when you print a set.
5. A quick way to remove duplicates from a list: `list(set([1, 1, 2]))`.

example :
```python
s = {1, 2, 2, 3, 3}
print(s)
print({1, 2, 3} & {2, 3, 4})
print({1, 2, 3} - {2, 3, 4})
```
output :
```
{1, 2, 3}
{2, 3}
{1}
```

---

## 7. Type Conversion
-- Changing a value from one type to another.

| Function | Example | Result |
|----------|---------|--------|
| `int()` | `int("42")` | `42` |
| `float()` | `float("3.5")` | `3.5` |
| `str()` | `str(10)` | `"10"` |
| `bool()` | `bool(0)` | `False` |
| `list()` | `list("abc")` | `['a', 'b', 'c']` |
| `tuple()` | `tuple([1, 2])` | `(1, 2)` |
| `set()` | `set([1, 1, 2])` | `{1, 2}` |

rules :
1. `int("3.5")` gives a `ValueError`. Use `int(float("3.5"))` instead.
2. `int("abc")` gives a `ValueError`, because the text is not a number.
3. `int(True)` gives `1` and `int(False)` gives `0`.
4. `input()` always returns a string. Convert it: `age = int(input())`.
5. Python does not change types for you in `+`. `"5" + 3` gives a `TypeError`.

---

## 8. Mutable vs Immutable

| | Mutable (can change) | Immutable (cannot change) |
|---|----------------------|---------------------------|
| Types | `list`, `dict`, `set` | `int`, `float`, `bool`, `str`, `tuple`, `None` |
| Change in place? | Yes | No |

why it matters :
1. With a mutable type, two names can point to the same object. A change through one name shows in the other.
2. With an immutable type, an update makes a new value, so the other name is not affected.

example :
```python
x = 5
y = x
y += 1
print(x, y)

a = [1, 2]
b = a
b.append(3)
print(a)
```
output :
```
5 6
[1, 2, 3]
```

---

## Quick Summary

| Type | Brackets | Ordered | Duplicates | Can change |
|------|----------|---------|------------|------------|
| `list` | `[ ]` | Yes | Yes | Yes |
| `tuple` | `( )` | Yes | Yes | No |
| `dict` | `{key: value}` | Yes (insertion order) | Keys must be unique | Yes |
| `set` | `{ }` | No | No | Yes |