"""
OpenAI: Spreadsheet with Dependent Cells

A cell holds either an integer or the sum of two other cells (a pair of cell
names). Support setCell(key, value) and getCell(key).

    set A=6, B=7, C=(A, B)   -> get C = 13
    set A=13                 -> get C = 20
    D=1, F=2, G=(D, F), B=(G, D), C=(B, G)
        -> B=4, C=7, D=1, G=3, F=2
    set D=(C, A) would create a cycle -> rejected (returns False), nothing changes

Trade-off discussion: read-heavy vs write-heavy. Computing on read makes set
O(1) and get O(n); caching values and pushing updates to dependents makes get
O(1) and set O(n).

Approaches:
1. SpreadSheetBFS (no cache): get BFS-traverses from the cell down to its leaf
   integers and sums them (a leaf reachable via several paths counts once per
   path). Time: set O(1), get O(n), Space: O(n).
2. SpreadSheetBFSWithCache: store each cell's value and a parent (dependents)
   map. On set, reject the update if it would create a cycle (the cell must
   not be reachable from its new children through the dependents graph),
   then push the value difference to all dependents with BFS (once per path).
   Time: set O(n), get O(1), Space: O(n).
3. SpreadSheet (recursive, no cache): Cell objects with an int value or two
   children; get recurses into children.
   Time: get O(n), Space: O(n).
"""
from collections import deque


class SpreadSheetBFS:
    def __init__(self):
        self.m = {}  # key -> int or (child1, child2)

    def get_cell(self, key):
        if key not in self.m:
            raise KeyError("Key not found")
        return self._bfs(key)

    def set_cell(self, key, val):
        self.m[key] = val

    def _bfs(self, key):
        q = deque([key])
        res = 0
        while q:
            curr = q.popleft()
            val = self.m[curr]
            if isinstance(val, int):
                res += val
            else:
                for child in val:
                    if child:
                        q.append(child)
        return res


class SpreadSheetBFSWithCache:
    def __init__(self):
        self.m = {}
        self.parents = {}  # cell -> set of cells depending on it
        self.values = {}

    def _parents_of(self, key):
        return self.parents.setdefault(key, set())

    def has_cyclic(self, key):
        """True if key is reachable from itself through the dependents graph."""
        visited = set()
        stack = list(self._parents_of(key))
        while stack:
            cur = stack.pop()
            if cur == key:
                return True
            if cur in visited:
                continue
            visited.add(cur)
            stack.extend(self._parents_of(cur))
        return False

    def get_cell(self, key):
        if key not in self.values:
            raise KeyError("Key not found")
        return self.values[key]

    def _parse(self, val):
        """Return (value, children list) for an int or a (child1, child2) pair."""
        if isinstance(val, int):
            return val, []
        c1, c2 = val
        return self.values.get(c1, 0) + self.values.get(c2, 0), [c1, c2]

    def set_cell(self, key, val):
        value, children = self._parse(val)
        for c in children:
            self._parents_of(c).add(key)
        if self.has_cyclic(key):
            for c in children:
                self._parents_of(c).discard(key)
            return False

        if key not in self.m:
            self.m[key] = val
            self.values[key] = value
            return True

        prev_value, prev_children = self._parse(self.m[key])
        self.m[key] = val
        # Drop the old dependency edges, then restore the ones that are still used.
        for c in prev_children:
            self._parents_of(c).discard(key)
        for c in children:
            self._parents_of(c).add(key)

        self._update_parent_values(key, value - self.values[key])
        return True

    def _update_parent_values(self, key, diff):
        q = deque([key])
        while q:
            curr = q.popleft()
            self.values[curr] += diff
            for p in self._parents_of(curr):
                q.append(p)


class Cell:
    def __init__(self, val=0, child1="", child2=""):
        self.val = val
        self.child1 = child1
        self.child2 = child2


class SpreadSheet:
    """Recursive version without caching."""

    def __init__(self):
        self.m = {}

    def get(self, key):
        if key not in self.m:
            raise KeyError(key)
        cell = self.m[key]
        if not cell.child1 and not cell.child2:
            return cell.val
        return self.get(cell.child1) + self.get(cell.child2)

    def set(self, key, cell):
        self.m[key] = cell


if __name__ == "__main__":
    # --- no cache ---
    ss = SpreadSheetBFS()
    ss.set_cell("A", 6)
    ss.set_cell("B", 7)
    ss.set_cell("C", ("A", "B"))
    assert (ss.get_cell("A"), ss.get_cell("B"), ss.get_cell("C")) == (6, 7, 13)
    ss.set_cell("A", 13)
    assert ss.get_cell("C") == 20

    ss.set_cell("C", ("B", "G"))
    ss.set_cell("B", ("G", "D"))
    ss.set_cell("G", ("D", "F"))
    ss.set_cell("D", 1)
    ss.set_cell("F", 2)
    assert [ss.get_cell(k) for k in "BCDGF"] == [4, 7, 1, 3, 2]
    try:
        ss.get_cell("Z")
        assert False
    except KeyError:
        pass

    # --- with cache (matches the C++ main) ---
    ss = SpreadSheetBFSWithCache()
    ss.set_cell("A", 6)
    ss.set_cell("B", 7)
    ss.set_cell("C", ("A", "B"))
    assert (ss.get_cell("A"), ss.get_cell("B"), ss.get_cell("C")) == (6, 7, 13)
    ss.set_cell("A", 13)
    assert ss.get_cell("C") == 20

    ss.set_cell("D", 1)
    ss.set_cell("F", 2)
    ss.set_cell("G", ("D", "F"))
    ss.set_cell("B", ("G", "D"))
    ss.set_cell("C", ("B", "G"))
    assert [ss.get_cell(k) for k in "BCDGF"] == [4, 7, 1, 3, 2]

    # Cycle detection: D depends on C which depends on D.
    assert ss.set_cell("D", ("C", "A")) is False
    assert [ss.get_cell(k) for k in "BCDGF"] == [4, 7, 1, 3, 2]
    # Updating a leaf still propagates to every dependent (once per path).
    assert ss.set_cell("D", 2) is True
    assert [ss.get_cell(k) for k in "BCDGF"] == [6, 10, 2, 4, 2]

    # --- recursive sheet ---
    sheet = SpreadSheet()
    sheet.set("A", Cell(6))
    sheet.set("B", Cell(7))
    sheet.set("C", Cell(0, "A", "B"))
    assert (sheet.get("A"), sheet.get("B"), sheet.get("C")) == (6, 7, 13)
    sheet.set("A", Cell(13))
    assert sheet.get("C") == 20

    print("All tests passed.")
