# Quick Sort in Python

Partition around random pivots, skipping equal values and recursing on the shorter side.

## Worked test case

```python
import unittest
from solution import sort_values

class Example(unittest.TestCase):
    def test_example(self):
        values = [5, -2, 4, 4, 0]
        sort_values(values)
        self.assertEqual(values, [-2, 0, 4, 4, 5])
```

## Big O complexity

Expected O(n log n) time and worst-case O(n²) time. O(log n) stack space.

## Run the tests

```sh
python3 -m unittest -v
```
