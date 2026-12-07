"""
Amazon OA: Minimum Binary String Value / Good Weight Lifting Equipment

Problem 1 (getMinMoves): plates holds n distinct weights. The equipment is
"good" when plates[0] is the lightest and plates[n-1] is the heaviest. One move
swaps two adjacent plates. Return the minimum number of moves.

    [3, 2, 1]        -> 3
    [2, 4, 3, 1, 6]  -> 3
    [4, 11, 9, 10, 12] -> 0

Problem 2 (minBinaryStringVal): s consists of '0', '1' and '!' where each '!'
can be replaced by '0' or '1'. The value of a filled string is
    (#subsequences "01") * val1 + (#subsequences "10") * val2
Return the minimum value over all fillings, modulo 1e9 + 7.

    "01!", val1=1, val2=2 -> "011" = 2*1 + 0*2 = 2  ("010" would be 1*1 + 1*2 = 3)

(The C++ original only contains an empty stub for problem 2; the solution here
is written from the problem statement.)

Approaches:
1. Problem 1 - Greedy: moving the lightest plate to the front costs its index,
   moving the heaviest to the back costs n-1-index; if the lightest is to the
   right of the heaviest, one swap is shared, so subtract 1.
   Time: O(n), Space: O(1).
2. Problem 2 - Brute force over all fillings: O(2^k * n) for k '!' characters.
   Used only to validate the faster solution.
3. Problem 2 - Monotone split: the cost is linear in each '!' choice plus a
   negative pairwise term, so an optimal filling has the form "first t '!' = a,
   the rest = b" for a in {0, 1}. Try every split t and evaluate in one pass.
   Time: O(n * k), Space: O(1).
"""
from itertools import product

MOD = 10**9 + 7


def min_swap(plates):
    """Minimum adjacent swaps so plates[0] is the min and plates[-1] is the max."""
    n = len(plates)
    min_pos = plates.index(min(plates))
    max_pos = plates.index(max(plates))
    return min_pos + (n - 1 - max_pos) + (-1 if min_pos > max_pos else 0)


def _value(s, val1, val2):
    """Exact value of a fully specified binary string."""
    zeros = ones = 0
    count01 = count10 = 0
    for ch in s:
        if ch == "0":
            count10 += ones
            zeros += 1
        else:
            count01 += zeros
            ones += 1
    return count01 * val1 + count10 * val2


def min_binary_str_val_brute(s, val1, val2):
    """Try every filling of '!' (exponential, for validation only)."""
    slots = [i for i, ch in enumerate(s) if ch == "!"]
    best = None
    for bits in product("01", repeat=len(slots)):
        chars = list(s)
        for i, b in zip(slots, bits):
            chars[i] = b
        v = _value(chars, val1, val2)
        if best is None or v < best:
            best = v
    return best % MOD


def min_binary_str_val(s, val1, val2):
    """Minimum string value modulo MOD using the monotone split property."""
    slots = [i for i, ch in enumerate(s) if ch == "!"]
    k = len(slots)
    best = None
    for first, second in (("0", "1"), ("1", "0")):
        for t in range(k + 1):
            chars = list(s)
            for idx, pos in enumerate(slots):
                chars[pos] = first if idx < t else second
            v = _value(chars, val1, val2)
            if best is None or v < best:
                best = v
    return best % MOD


if __name__ == "__main__":
    assert min_swap([3, 2, 1]) == 3
    assert min_swap([2, 4, 3, 1, 6]) == 3
    assert min_swap([4, 11, 9, 10, 12]) == 0

    assert min_binary_str_val("01!", 1, 2) == 2
    assert min_binary_str_val_brute("01!", 1, 2) == 2
    assert min_binary_str_val("!!!", 1, 1) == 0
    assert min_binary_str_val("", 5, 5) == 0

    import random

    rng = random.Random(7)
    for _ in range(400):
        n = rng.randint(0, 10)
        s = "".join(rng.choice("01!") for _ in range(n))
        v1, v2 = rng.randint(0, 9), rng.randint(0, 9)
        assert min_binary_str_val(s, v1, v2) == min_binary_str_val_brute(s, v1, v2), (s, v1, v2)

    print("All tests passed.")
