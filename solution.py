from random import randrange


def sort_values(values):
    """Partition around random pivots, skipping equal values and recursing on the shorter side."""
    def sort(lo, hi):
        while hi - lo > 1:
            pivot = values[randrange(lo, hi)]
            left = cursor = lo
            right = hi
            while cursor < right:
                if values[cursor] < pivot:
                    values[left], values[cursor] = values[cursor], values[left]
                    left += 1
                    cursor += 1
                elif values[cursor] > pivot:
                    right -= 1
                    values[right], values[cursor] = values[cursor], values[right]
                else:
                    cursor += 1
            if left - lo < hi - right:
                sort(lo, left)
                lo = right
            else:
                sort(right, hi)
                hi = left

    sort(0, len(values))
