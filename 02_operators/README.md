# Python Operators

## What is an operator?
-- An operator is a symbol that does an action on values.

## What is an operand?
-- An operand is the value the operator works on.

example :
```python
print(5 + 3)
```
output : `8`
(`+` is the operator, `5` and `3` are operands)

---

## 1. Arithmetic Operators
-- Used to do maths.

| Operator | Name | Example | Result |
|----------|------|---------|--------|
| `+` | Addition | `7 + 3` | `10` |
| `-` | Subtraction | `7 - 3` | `4` |
| `*` | Multiplication | `7 * 3` | `21` |
| `/` | Division | `7 / 2` | `3.5` |
| `//` | Floor division | `7 // 2` | `3` |
| `%` | Modulus (remainder) | `7 % 2` | `1` |
| `**` | Power | `2 ** 3` | `8` |

rules :
1. `/` always gives a float. `10 / 5` gives `2.0`.
2. `//` rounds down toward negative infinity. `-9 // 2` gives `-5`.
3. `%` result takes the sign of the right side number. `-9 % 4` gives `3`.

example :
```python
print(15 / 4)
print(15 // 4)
print(15 % 4)
print(2 ** 5)
```
output :
```
3.75
3
3
32
```

---

## 2. Comparison Operators
-- Used to compare two values. The result is always `True` or `False`.

| Operator | Name | Example | Result |
|----------|------|---------|--------|
| `==` | Equal to | `5 == 5` | `True` |
| `!=` | Not equal to | `5 != 3` | `True` |
| `>` | Greater than | `5 > 3` | `True` |
| `<` | Less than | `5 < 3` | `False` |
| `>=` | Greater than or equal to | `5 >= 5` | `True` |
| `<=` | Less than or equal to | `4 <= 3` | `False` |

rules :
1. `==` checks the value, not the type. `10 == 10.0` is `True`.
2. `"10" == 10` is `False` (string and number are not equal).
3. Strings are compared letter by letter using Unicode numbers. `"a"` is 97 and `"B"` is 66, so `"a" > "B"` is `True`.
4. Chaining is allowed. `3 < 5 < 4` means `3 < 5 and 5 < 4`, so it is `False`.

example :
```python
print(10 == 10.0)
print("apple" < "banana")
print(1 < 2 < 3 < 4)
print([1, 2] == [1, 2])
```
output :
```
True
True
True
True
```

---

## 3. Logical Operators
-- Used to join conditions.

| Operator | Meaning | Example | Result |
|----------|---------|---------|--------|
| `and` | Both must be true | `True and False` | `False` |
| `or` | At least one must be true | `True or False` | `True` |
| `not` | Reverses the value | `not True` | `False` |

rules :
1. Falsy values: `0`, `0.0`, `""`, `[]`, `{}`, `()`, `None`, `False`. Everything else is truthy.
2. `or` returns the first truthy value (else the last one).
3. `and` returns the first falsy value (else the last one).
4. `and` and `or` return one of the values, not always `True` or `False`.
5. Order of work: `not`, then `and`, then `or`.
6. Short-circuit: Python stops as soon as the answer is known.

example :
```python
print(0 or 5)
print(3 and 7)
print("" or "default")
print(None and 10)
print(not 0)
```
output :
```
5
7
default
None
True
```

---

## 4. Assignment Operators
-- Used to store a value in a variable.

| Operator | Same as | Example (x = 10) | x becomes |
|----------|---------|------------------|-----------|
| `=` | assign | `x = 10` | `10` |
| `+=` | `x = x + 3` | `x += 3` | `13` |
| `-=` | `x = x - 3` | `x -= 3` | `7` |
| `*=` | `x = x * 3` | `x *= 3` | `30` |
| `/=` | `x = x / 4` | `x /= 4` | `2.5` |
| `//=` | `x = x // 3` | `x //= 3` | `3` |
| `%=` | `x = x % 3` | `x %= 3` | `1` |
| `**=` | `x = x ** 2` | `x **= 2` | `100` |
| `:=` | walrus | `(y := 5) + 1` | `6` |

rules :
1. Python has no `++` or `--`. Use `x += 1`.
2. `/=` always makes the value a float.
3. Swap two variables: `a, b = b, a`.
4. Walrus `:=` assigns a value and gives it back in the same expression. Keep it inside brackets.

example :
```python
x = 10
x += 5
print(x)
x //= 4
print(x)

a, b = 3, 8
a, b = b, a
print(a, b)

print((n := 4) * 2, n)
```
output :
```
15
3
8 3
8 4
```

---

## 5. Identity Operators
-- Check if two names point to the same object in memory.

| Operator | Meaning | Example |
|----------|---------|---------|
| `is` | Same object | `a is b` |
| `is not` | Different object | `a is not b` |

rules :
1. `==` compares values. `is` compares the object itself.
2. Use `is` to check `None`: `if x is None:`.
3. Do not use `is` to compare numbers or strings.

example :
```python
a = [1, 2, 3]
b = [1, 2, 3]
c = a
print(a == b)
print(a is b)
print(a is c)
```
output :
```
True
False
True
```

---

## 6. Membership Operators
-- Check if a value is present inside a sequence.

| Operator | Meaning | Example | Result |
|----------|---------|---------|--------|
| `in` | Value is present | `3 in [1, 2, 3]` | `True` |
| `not in` | Value is not present | `4 not in [1, 2, 3]` | `True` |

rules :
1. On a string, `in` checks for a substring. `"ell" in "hello"` is `True`.
2. On a dictionary, `in` checks the keys, not the values.
3. To check values in a dictionary, use `d.values()`.

example :
```python
d = {"name": "Sam", "age": 20}
print("name" in d)
print("Sam" in d)
print("Sam" in d.values())
```
output :
```
True
False
True
```

---

## 7. Bitwise Operators
-- Work on the binary (0 and 1) form of integers.

| Operator | Name | Example | Result |
|----------|------|---------|--------|
| `&` | AND | `6 & 3` | `2` |
| `\|` | OR | `6 \| 3` | `7` |
| `^` | XOR | `6 ^ 3` | `5` |
| `~` | NOT | `~6` | `-7` |
| `<<` | Left shift | `1 << 4` | `16` |
| `>>` | Right shift | `20 >> 2` | `5` |

how it works (6 = 110, 3 = 011) :
```
&  -> 010 = 2   (1 only if both bits are 1)
|  -> 111 = 7   (1 if any bit is 1)
^  -> 101 = 5   (1 only if bits are different)
```

rules :
1. `~x` is always `-(x + 1)`.
2. `x << n` is the same as `x * 2**n`.
3. `x >> n` is the same as `x // 2**n`.
4. `x ^ x` is `0` and `x ^ 0` is `x`.
5. Do not mix up `&` `|` with `and` `or`.

example :
```python
print(6 & 3)
print(6 | 3)
print(6 ^ 3)
print(~6)
print(1 << 4)
print(20 >> 2)
```
output :
```
2
7
5
-7
16
5
```

---

## Operator Precedence (high to low)
1. `**`
2. `~`
3. `*` `/` `//` `%`
4. `+` `-`
5. `<<` `>>`
6. `&`
7. `^`
8. `|`
9. `==` `!=` `>` `<` `>=` `<=` `is` `in`
10. `not`
11. `and`
12. `or`

tip : when you are not sure, use brackets `( )`.