"""
Instacart: Password Characters from Matrix Chunks (streamed from STDIN)

Part 1: STDIN holds a first line "[X, Y]" followed by a matrix of characters.
([0, 0] is the bottom-left character.) Print the character at X columns right
and Y rows up.

    [2, 4]
    AFKPU
    BGLQV
    CHMRW
    DINSX
    EJOTY        -> K

Part 2: the input is a series of chunks, each with an extra first line giving
the 0-based index of the password character that the chunk encodes. Chunks are
separated by a blank line (or simply by the next index line). Assemble the
password in index order.

    1 / [5, 6] / <7 rows>   -> 'I'
    0 / [0, 1] / <2 rows>   -> 'H'
    password: "HI"

Part 3: the input is several passwords back to back; a password ends when an
index repeats. Read only enough of the stream to return the first password.

Approaches:
1. Streaming column window: for each chunk keep only a deque of the last Y+1
   characters of column X while reading rows top to bottom; the front of the
   deque is the answer once the chunk ends, so the full matrix is never stored.
   Parts 2 and 3 repeat this per chunk and place each character at its index;
   part 3 stops when it sees an already-seen index.
   Time: O(R) per chunk for R rows (O(total lines read) overall),
   Space: O(Y) per chunk.
"""
import re
from collections import deque


class Entity:
    def __init__(self, x, y, idx=-1):
        self.x = x
        self.y = y
        self.idx = idx
        self.dq = deque()

    def add(self, row):
        if self.x >= len(row):
            raise RuntimeError("x out of bounds")
        self.dq.append(row[self.x])
        if len(self.dq) > self.y + 1:
            self.dq.popleft()

    def get(self):
        if len(self.dq) != self.y + 1:
            raise RuntimeError("y out of bounds")
        return self.dq[0]


class _Stream:
    """Line stream with one line of lookahead."""

    def __init__(self, lines):
        self._it = iter(lines)
        self._buf = None

    def peek(self):
        if self._buf is None:
            self._buf = next(self._it, None)
        return self._buf

    def next_line(self):
        line = self.peek()
        self._buf = None
        return line


def _parse_xy(line):
    x, y = map(int, re.findall(r"-?\d+", line)[:2])
    return x, y


class Parser:
    def __init__(self, lines):
        self.stream = _Stream(lines)
        self.seen = set()  # Part 3

    def parse(self):
        """Part 1: a single '[x, y]' header followed by the matrix."""
        x, y = _parse_xy(self.stream.next_line())
        e = Entity(x, y)
        while self.stream.peek() is not None:
            e.add(self.stream.next_line())
        return e

    def _parse_chunk(self):
        idx = int(self.stream.next_line())
        if idx in self.seen:  # Part 3: index repeated -> next password begins
            return None
        self.seen.add(idx)

        x, y = _parse_xy(self.stream.next_line())
        e = Entity(x, y, idx)
        # A leading digit means the next chunk's index line has started.
        while True:
            line = self.stream.peek()
            if line is None or line == "" or line[0].isdigit():
                break
            e.add(self.stream.next_line())
        if self.stream.peek() == "":
            self.stream.next_line()  # consume the blank separator
        return e

    def parse_list(self):
        """Parts 2 and 3: chunks until EOF or until an index repeats."""
        res = []
        while self.stream.peek() not in (None, ""):
            e = self._parse_chunk()
            if e is None:
                break
            res.append(e)
        return res


def part1(lines):
    return Parser(lines).parse().get()


def get_pw(lines):
    """Parts 2/3: the (first) password."""
    entities = Parser(lines).parse_list()
    res = [" "] * len(entities)
    for e in entities:
        res[e.idx] = e.get()
    return "".join(res)


if __name__ == "__main__":
    test1 = ["[4,1]", "AFKPU", "BGLQV", "CHMRW", "DINSX", "EJOTY"]
    assert part1(test1) == "X"
    assert part1(["[2, 4]", "AFKPU", "BGLQV", "CHMRW", "DINSX", "EJOTY"]) == "K"

    big = ["RXIBDIBF", "DVMPXTBG", "BMWAERXR", "UPEIJGMW", "YTALDXDH", "JNPMOUEJ", "XDRHCHWG"]
    small = ["HUTQW3", "NLEVCU"]

    part2 = ["1", "[5, 6]"] + big + ["2", "[0, 1]"] + small + ["0", "[3, 6]"] + big
    assert get_pw(part2) == "BIH"

    # Part 3: several passwords back to back; only the first is returned.
    part3 = (
        ["1", "[5, 6]"] + big + ["2", "[0, 1]"] + small + ["0", "[3, 6]"] + big
        + ["2", "[5, 6]"] + big + [""]
        + ["1", "[0, 1]"] + small + [""]
        + ["0", "[3, 6]"] + big + [""]
        + ["1", "[1, 2]"] + big + [""]
    )
    assert get_pw(part3) == "BIH"

    # Chunks separated by blank lines.
    sep = ["0", "[0, 0]", "AB", "CD", "", "1", "[1, 1]", "AB", "CD"]
    assert get_pw(sep) == "CB"

    # Out-of-range coordinates raise.
    try:
        part1(["[9, 0]", "AB"])
        assert False
    except RuntimeError:
        pass

    print("All tests passed.")
