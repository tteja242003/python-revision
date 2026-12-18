# Python Conditional Statements

## What is a conditional statement?
-- A conditional statement lets the program choose which code to run, based on a condition that is `True` or `False`.

---

## 1. if, elif, else

example :
```python
age = 20

if age >= 18:
    print("adult")
elif age >= 13:
    print("teen")
else:
    print("child")
```
output :
```
adult
```

| Keyword | Meaning |
|---------|---------|
| `if` | Runs its block if the condition is `True` |
| `elif` | "else if". Checked only if all earlier conditions were `False` |
| `else` | Runs if no earlier condition was `True`. It has no condition |

rules :
1. A colon `:` is needed at the end of the `if`, `elif` and `else` lines.
2. Indentation decides what is inside the block. Use 4 spaces. A wrong indent gives an `IndentationError`.
3. You can have one `if`, any number of `elif`, and at most one `else`.
4. Python checks from top to bottom and runs only the first `True` block. It then skips the rest.
5. Separate `if` statements are different. Each one is checked on its own, so more than one can run.
6. `=` assigns and `==` compares. `if x = 5:` is a `SyntaxError`.
7. There are no brackets or `{ }`. Write `if x > 5:`.
8. Code after the block with no indent is outside the block, so it always runs.

`if` + `elif` vs two separate `if`s :
```python
x = 10
if x > 5:
    print("A")
elif x > 1:
    print("B")
```
output :
```
A
```

```python
x = 10
if x > 5:
    print("A")
if x > 1:
    print("B")
```
output :
```
A
B
```

example :
```python
marks = 85
if marks >= 90:
    print("A")
if marks >= 80:
    print("B")
if marks >= 70:
    print("C")
```
output :
```
B
C
```

---

## 2. Truthy and Falsy
-- Python checks truthiness, so the condition does not need to be a boolean.

| Falsy values | Truthy values |
|--------------|---------------|
| `0`, `0.0`, `""`, `[]`, `{}`, `()`, `set()`, `None`, `False` | `"0"`, `"False"`, `" "`, `[0]`, `-1` |

rules :
1. `"0"` is a non-empty string, so it is truthy.
2. `" "` (one space) is also truthy.
3. For a list, use `if items:` instead of `if len(items) > 0:`.

example :
```python
x = "0"
if x:
    print("truthy")
else:
    print("falsy")

items = []
if items:
    print("has items")
else:
    print("empty")
```
output :
```
truthy
empty
```

---

## 3. Nested if
-- An `if` inside another `if`. The inner one is checked only when the outer one is `True`.

example :
```python
age = 25
has_id = True

if age >= 18:
    if has_id:
        print("entry allowed")
    else:
        print("show your ID")
else:
    print("too young")
```
output :
```
entry allowed
```

tip : nested code can be shorter with `and`:
```python
if age >= 18 and has_id:
    print("entry allowed")
```
Use nesting when each case needs a different message.

rules :
1. An `else` belongs to the `if` at the same indent level.
2. Avoid very deep nesting. Use `and`, an early `return`, or `match`.

example :
```python
x = 8
if x > 5:
    if x > 10:
        print("A")
    else:
        print("B")
else:
    print("C")
```
output :
```
B
```

---

## 4. Combining Conditions

| Operator | Example | Meaning |
|----------|---------|---------|
| `and` | `x > 0 and x < 10` | Both must be true |
| `or` | `x < 0 or x > 10` | At least one must be true |
| `not` | `not done` | Reverses the value |
| `in` | `ch in "aeiou"` | Value is inside a sequence |
| `is None` | `x is None` | Checks for `None` |
| chaining | `0 < x < 10` | Same as `x > 0 and x < 10` |

rules :
1. Python uses short-circuiting. `if x != 0 and 10 / x > 2:` never divides by zero.
2. Use `x is None`, not `x == None`.
3. Use `if flag:` instead of `if flag == True:`.
4. Put the most specific condition first. Check `marks >= 90` before `marks >= 80`.

common bug :
```python
x = 3
if x == 1 or 2:
    print("yes")
else:
    print("no")
```
output :
```
yes
```
why : Python reads it as `(x == 1) or (2)`. `2` is truthy, so it is always true.

correct way :
```python
x = 3
if x in (1, 2):
    print("yes")
else:
    print("no")
```
output :
```
no
```

example :
```python
x = 7
if 0 < x < 10:
    print("single digit")

x = 0
if x != 0 and 10 / x > 2:
    print("big")
else:
    print("safe")

marks = 85
if marks >= 50:
    print("pass")
elif marks >= 80:
    print("distinction")
```
output :
```
single digit
safe
pass
```
note : the last one prints `pass` because the first true block runs and the `elif` is skipped. To get `distinction`, check `marks >= 80` first.

---

## 5. One-Line if (Ternary)

pattern : `value_if_true if condition else value_if_false`

example :
```python
age = 20
status = "adult" if age >= 18 else "minor"
print(status)

a = 4
b = 9
bigger = a if a > b else b
print(bigger)
```
output :
```
adult
9
```

rules :
1. The condition is in the middle. This is different from JavaScript's `condition ? a : b`.
2. Short one-line statement: `if x > 5: print("big")`. It works only for one simple line.
3. Use `pass` as a placeholder for an empty block: `if x > 5: pass`. An empty block without it gives a `SyntaxError`.

---

## 6. match and case
-- `match` is Python's version of `switch`. It was added in Python 3.10. Check your version with `python --version`.

example :
```python
day = 3

match day:
    case 1:
        print("Mon")
    case 2:
        print("Tue")
    case 3:
        print("Wed")
    case _:
        print("Other")
```
output :
```
Wed
```

| Part | Meaning |
|------|---------|
| `match value:` | The value to check |
| `case pattern:` | A pattern to compare against |
| `case _:` | Wildcard. Matches anything, like `else` or `default` |

### Useful patterns

| Pattern | Example | Meaning |
|---------|---------|---------|
| Literal | `case 5:` or `case "red":` | Matches that exact value |
| OR | `case "red" \| "orange":` | Matches any one of them |
| Guard | `case x if x < 0:` | Matches only if the extra `if` is true |
| Sequence | `case (0, y):` | Matches a tuple or list of that shape, and `y` gets the value |
| Dictionary | `case {"action": "go", "dir": d}:` | Matches a dict with those keys, and `d` gets the value |

rules :
1. No fall-through. Only the first matching case runs. There is no `break`.
2. If no case matches and there is no `case _:`, nothing happens and there is no error.
3. `case _:` must be the last case, because it matches everything.
4. A plain name in a case is not a comparison. It captures the value into that name. `case x:` matches anything and sets `x`.
5. The type matters. `case 1:` does not match the string `"1"`.
6. `match` is a soft keyword. You can still use `match` as a variable name, but avoid it.
7. For 2 or 3 simple cases, `if` and `elif` are fine. Use `match` for many cases or for matching shapes.

example :
```python
color = "green"
match color:
    case "red" | "orange":
        print("warm")
    case "green" | "blue":
        print("cool")
    case _:
        print("unknown")

x = 10
match x:
    case 5:
        print("five")
    case 10:
        print("ten")
    case 10:
        print("again ten")

x = 99
match x:
    case 1:
        print("one")
    case 2:
        print("two")
print("end")
```
output :
```
cool
ten
end
```

guard example :
```python
n = 15
match n:
    case x if x < 0:
        print("negative")
    case x if x < 10:
        print("small")
    case _:
        print("big")
```
output :
```
big
```

sequence and dictionary example :
```python
point = (0, 5)
match point:
    case (0, 0):
        print("origin")
    case (0, y):
        print(f"on y-axis at {y}")
    case (x, 0):
        print(f"on x-axis at {x}")
    case _:
        print("elsewhere")

cmd = {"action": "go", "dir": "north"}
match cmd:
    case {"action": "stop"}:
        print("stopping")
    case {"action": "go", "dir": d}:
        print("going", d)
```
output :
```
on y-axis at 5
going north
```

---

## 7. Common Mistakes

| Mistake | Problem | Fix |
|---------|---------|-----|
| `if x = 5:` | `=` assigns | `if x == 5:` |
| `if x == 1 or 2:` | Always true | `if x in (1, 2):` |
| `if flag == True:` | Works but is wordy | `if flag:` |
| `if x == None:` | Not the standard way | `if x is None:` |
| `if a == 0.3` with floats | `0.1 + 0.2` is not exactly `0.3` | `math.isclose(a, 0.3)` |
| Wrong order of `elif` | A later condition never runs | Put the most specific one first |
| Forgetting the colon `:` | `SyntaxError` | Add `:` |
| Mixed tabs and spaces | `TabError` | Use 4 spaces only |
| Empty block | `SyntaxError` | Write `pass` inside it |
| No indent after `if` | `IndentationError` | Indent the block |

float example :
```python
a = 0.1 + 0.2
if a == 0.3:
    print("equal")
else:
    print("not equal")
```
output :
```
not equal
```

`and` / `or` trick (be careful) :
```python
flag = True
print(flag and "" or "default")
```
output :
```
default
```
why : `True and ""` gives `""` (falsy), then `"" or "default"` gives `"default"`. The old `condition and a or b` trick breaks when `a` is falsy. Use `a if condition else b` instead.

other examples :
```python
if (n := len("hello")) > 3:
    print(n)

x = None
if x == False:
    print("A")
elif x is None:
    print("B")
```
output :
```
5
B
```

tips :
1. The walrus `:=` assigns and tests in one line.
2. `None` is falsy, but `None == False` is `False`. Check `None` with `is None`.
3. Compare strings with the same case: `name.lower() == "teja"`.

---

## Quick Summary

| Need | Use |
|------|-----|
| One choice | `if` |
| Two choices | `if` and `else` |
| Many choices | `if`, `elif`, `else` |
| Both conditions true | `and` |
| Value in a group | `in` |
| Choose a value in one line | `a if condition else b` |
| Many fixed values or shapes | `match` and `case` |