# On Equidistance in Manhattan Metric

Let us analyse the border of equidistance in two-dimensional space using Manhattan metric. In the following one ouf our
points will be located at the origin `0,0`. The other will move. It's location will be maked by `X`. 


## X = 4, 0

This produces a vertical line of equidistance as:

```
|..5
|..4
|..3
+--2--X---
|..3
|..4
|..5
```


# X = 4, 1

Now the line takes an S-shape

```
|.4|4
|.3|3
|.2\2.X
+--2\2-----
|..3|3
|..4|4
```


# X = 4, 2

The S-shape gets more pronounced

```
|.4
|.3..X
|..3..
+---3----
|....4
|....5
```


# X = 4, 3

One more S-shape

```
4|4
3|3---X
|.3\3..
|..3\3.
+---3|3--
|   4|4
|   5|5
```


# X = 4, 4

Once we hit the diagonal, the line is straight again

```
4----4
|.4...
|..4..
|...4.
+----4
```


# Conclusion

We can see from this example, that positions that lie inbetween the diagonals will border the region where the origin is
closer to the points to the right side. By an argument of symmetry, we can see, that this will hold true for all four
sectors given by the diagonals. That means, the area closest to a given point is **not** infinite if there is at least
one other point in every sector as defined by the diagonals.

Not the sectors:

```
\   .   /
 \  IV /
  \ . /
   \./
III.+..I.
   /.\
  / . \
 /  II \
/   .   \
```

Finally, we only need to evolve the state until only areas linked to points that do not have points in all four
directions grow.
