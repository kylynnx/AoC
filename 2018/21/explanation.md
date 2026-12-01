# Explanation

Translating the input to pseudocode gives

```
r4 = 123
r4 &= 456
r4 = int(r4 == 72)
ip += r4
ip = 0
r4 = 0
r5 = r4 | 65536
r4 = 1855046
r2 = r5 & 255
r4 += r2
r4 &= 16777215
r4 *= 65899
r4 &= 16777215
r2 = int(256 > r5)
ip += r2
ip += 1
ip = 27
r2 = 0
r1 = r2 + 1
r1 *= 256
r1 = int(r1 > r5)
r3 += r1
ip += 1
ip = 25
r2 += 1
ip = 17
r5 = r2
ip = 7
r2 = int(r4 == r0)
ip += r2
ip = 5
```

The first few lines

```
r4 = 123
r4 &= 456
r4 = int(r4 == 72)
ip += r4
ip = 0
```

can be ignored as `123 & 566 = 72` and the loop will only be activated if the equality does not hold. This is the
mentioned startup check.

Annotating the rest of the instructions with line numbers yields:

```
05 | r4 = 0
06 | r5 = r4 | 65536
...
28 | r2 = int(r4 == r0)
29 | ip += r2
30 | ip = 5
```

It can easily be seen that this is a loop starting with line 6 as long as the value of register `4` is not equal to
register `0`. Meaning the machine holds on equality. Taking a few more lines into account:

```
05 | r4 = 0
...
13 | r2 = int(256 > r5)
14 | ip += r2
15 | ip += 1
16 | ip = 27
...
28 | r2 = int(r4 == r0)
29 | ip += r2
30 | ip = 5
```

Lines 13 through 16 will jump the program to the halting check above when register `5` is smaller than `256`. In
combination, we can run the omitted code (`...`) as long as register `5` is larger than `256` and output the value of 
register `4` at that point. This will give us the minimal value for register `0` for the program to hold. That omitted
code can easily be translated to this loop:

```python
r5 = 65536
r4 = 1855046

while True:
    r4 = (((r4 + (r5 & 255)) & 16777215) * 65899) & 16777215

    if 256 > r5:
        break
    else:
        r5 //= 256
```

For the second part we no longer assume, that register `0` is set to a value such that the loop breaks in the first
iteration. Than we acquire a second loop as:

```python
def loop(value):
    r4 = 0

    while True:
        r5 = r4 | 65536
        r4 = 1855046
    
        while True:
            r4 = (((r4 + (r5 & 255)) & 16777215) * 65899) & 16777215
    
            if 256 > r5:
                if r4 == value:
                    return 
                else:
                    break
            else:
                r5 //= 256
```

where we named the possible values of register `0` for the program to halt `value` here. Assuming that a limited number
of values for the program to halt we can search for the largest unique value.
