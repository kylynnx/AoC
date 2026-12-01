# How This Solution Works

The `MONAD` program consists of 14 similar blocks (one for each digit of the model number). These can be divided into
two different types with 7 occurrences of each type. Further analysis shows that the only register shared between blocks
is the `z`one.

## `div z 1` Blocks
The first type of block (identified by the `div z 1` instruction) can be reduced to this behavior:

```
z = (26 * z + (id + b)) if id != z % 26 + a else z
```

The condition can be rearranged into `id - a != z % 26`. With the given values of `a` in the input `id - a` will always
be negative. Hence, the condition is always fulfilled, which brings our function down to:

```
z = 26 * z + (id + b)
```


## `div z 26` Blocks
The second type of blocks can be boiled down to:

```
z = (26 * (z // 26) + id + n2) if z % 26 + n1 != id else z // 26
```

As the reduced form of the first block type increases the maximal exponent of `z` in base 26, we need the second type to
reduce it by one. This is so the value of `z` can come back to zero. Leaving us with the condition:

```
z % 26 + a == id
```

Keeping in mind that the remainder (`z % 26`) will be the added bit of the previous `div z 1` type block we can
formulate the condition to constrain two indexes:

```
id_0 + b_0 == id_26 - a_26
```

## Pairs
Imagine the order of types is `1, 1, 26, 26`. In this case the above reasoning will give us a constraint between digit
pairs (0, 3) and (1, 2). As the first index will always be smaller than the second one, we can simply iterate over all
possible digits for the first one and keep the ones where `id + b_0 + a_26` is between 1 and 9. Smaller indexes note
digits to the left. Meaning choosing the largest allowed value for the left index and the constraint value for the right
index will lead to the maximal allowed model number. Taking the smallest will lead to the minimum.
