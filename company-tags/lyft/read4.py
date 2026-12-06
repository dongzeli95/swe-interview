"""
Lyft / LeetCode 158: Read N Characters Given Read4 II (Call Multiple Times)

read4(buf4) reads up to four consecutive characters from a file into buf4 and
returns how many were read (0 at end of file). Implement read(buf, n) that
reads up to n characters into buf using only read4, and may be called several
times (characters read by read4 but not yet consumed must be kept).

    file "ab":   read(1) -> "a", read(2) -> "b"
    file "a":    read(0) -> "", read(1) -> "a", read(2) -> ""

Approaches:
1. Keep an internal 4-char buffer with a read position and a write position.
   When they meet, refill with read4; a zero refill means EOF. Copy one
   character at a time into buf.
   Time: O(n) per call, Space: O(1).

The C++ file only contains the Solution class (read4 is supplied by the judge),
so a small in-memory Reader4 is provided for the tests.
"""


class Reader4:
    """Simulated file exposing only read4."""

    def __init__(self, content):
        self._content = content
        self._pos = 0

    def read4(self, buf4):
        chunk = self._content[self._pos:self._pos + 4]
        self._pos += len(chunk)
        for i, ch in enumerate(chunk):
            buf4[i] = ch
        return len(chunk)


class Solution(Reader4):
    def __init__(self, content=""):
        super().__init__(content)
        self.read_pos = 0
        self.write_pos = 0
        self.buff = [""] * 4

    def read(self, buf, n):
        """Read up to n chars into buf (a list); return the number read."""
        for i in range(n):
            if self.read_pos == self.write_pos:
                self.write_pos = self.read4(self.buff)
                self.read_pos = 0
                if self.write_pos == 0:
                    return i
            buf[i] = self.buff[self.read_pos]
            self.read_pos += 1
        return n


def _read(sol, n):
    buf = [""] * max(n, 1)
    cnt = sol.read(buf, n)
    return "".join(buf[:cnt])


if __name__ == "__main__":
    sol = Solution("ab")
    assert [_read(sol, 1), _read(sol, 2)] == ["a", "b"]

    sol = Solution("a")
    assert [_read(sol, 0), _read(sol, 1), _read(sol, 2)] == ["", "a", ""]

    sol = Solution("abcdefghij")
    assert [_read(sol, 3), _read(sol, 3), _read(sol, 10), _read(sol, 1)] == ["abc", "def", "ghij", ""]

    sol = Solution("")
    assert _read(sol, 5) == ""

    print("All tests passed.")
