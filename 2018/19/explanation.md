# Explanation

Translating the input into pseudocode gives us:
```
ip += 16
r5 = 1
r2 = 1
r3 = r5 * r2
r3 = 1 if r3 == r4 else 0
ip += r3
ip += 1
r0 += r5
r2 += 1
r3 = 1 if r2 > r4 else 0
ip += r3
ip = 2
r5 += 1
r3 = 1 if r5 > r4 else 0
ip += r3
ip = 1
ip = ip * ip
r4 += 2
r4 *= r4
r4 *= ip
r4 *= 11
r3 += 1
r3 *= ip
r3 += 3
r4 += r3
ip += r0
ip = 0
r3 = ip
r3 *= ip
r3 += ip
r3 *= ip
r3 *= 14
r3 *= ip
r4 += r3
r0 = 0
ip = 0
```

The first instruction jumps ahead to line 17 (note that line numbers start at 0). The line just before that is
`ip = ip * ip`, which basically is a halt instruction since it can be written as `ip = 16 * 16` replacing ip by the line
number. This replacing is possible since a line is only executed if the pointer `ip` matches the lline number.


With that replacement the lines after that halt become:

```
r4 += 2
r4 *= r4
r4 *= 19
r4 *= 11
r3 += 1
r3 *= 22
r3 += 3
r4 += r3
ip += r0
ip = 0
r3 = 27
r3 *= 28
r3 += 29
r3 *= 30
r3 *= 14
r3 *= 32
r4 += r3
r0 = 0
ip = 0
```

As we can see, the last two lines set register `0` to `0` and jump to line 1. So presumably the other code is only
executed once. The pointer manipulation in the middle skips the second part of our setup if register `0` is `0`.

Let us rewrite in python:

```python
def setup(start_value: int):
    initial = 4 * 19 * 11 + (22 + 3)
    
    if start_value > 0:
        initial += (27 * 28 + 29) * 30 * 14 * 32

    return initial

```

So the starting value of register `4` will be the result of the above function for the loop described by the other part
of the input

```
r5 = 1
r2 = 1
r3 = r5 * r2
r3 = 1 if r3 == r4 else 0
ip += r3
ip += 1
r0 += r5
r2 += 1
r3 = 1 if r2 > r4 else 0
ip += r3
ip = 2
r5 += 1
r3 = 1 if r5 > r4 else 0
ip += r3
ip = 1
HALT
```

In principle this contains two blocks like this:

```
r2 = 1
...
r2 += 1
r3 = 1 if r2 > r4 else 0
ip += r3
ip = 2
```

which executes the omitted code for all values of register `2` between `1` and the value of register `4` inclusive
before resetting the loop. A second such block is built for register `5`. Meaning we can begin the loop function with
a double loop over all these numbers as:

```python
def loop(value: int):
    for n in range(1, value + 1):
        for m in range(1, value + 1):
            pass

```

The inner code of the two loops is given by:

``
r3 = r5 * r2
r3 = 1 if r3 == r4 else 0
ip += r3
ip += 1
r0 += r5
``

which can quite easily be seen to add the value of register `5` to register `0` if the product of register `5` and
register `2` is the value of register `4`. In our loop function:

```python
def loop(value: int) -> int:
    result = 0
    for n in range(1, value + 1):
        for m in range(1, value + 1):
            if n * m == value:
                result += n
    return result

```

In other words this function sums up the divisors of our the initial value. So the whole solution can be written down
as:

```python
def main():
    part_one_value = setup(False)
    print(get_divisor_sum(part_one_value))

    part_two_value = setup(True)
    print(get_divisor_sum(part_two_value))

    
def setup(huge: bool) -> int:
    initial = 4 * 19 * 11 + (22 + 3)
    
    if huge:
        initial += (27 * 28 + 29) * 30 * 14 * 32

    return initial
    
def get_divisor_sum(value: int) -> int:
    divisor_sum = 0
    
    for divisor in range(1, value + 1):
        if value % divisor == 0:
            divisor_sum += divisor

    return divisor_sum

```