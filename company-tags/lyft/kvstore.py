"""
Lyft: Versioned Key-Value Store

Process commands read from STDIN:
    PUT <key> <int>        store the value and print  PUT(#<version>) key = value
    GET <key>              print the latest value:    GET key = value
    GET <key> <version>    print the value as of the given global version:
                           GET key(#<version>) = value
Versions are a global, monotonically increasing counter starting at 1 that is
incremented by every PUT. Missing values print <NULL>. A versioned GET returns
the value of the latest PUT to that key whose version <= the requested one.

    PUT key1 5          PUT(#1) key1 = 5
    PUT key2 6          PUT(#2) key2 = 6
    GET key1            GET key1 = 5
    GET key1 1          GET key1(#1) = 5
    GET key2 2          GET key2(#2) = 6
    PUT key1 7          PUT(#3) key1 = 7
    GET key1 2          GET key1(#2) = 5
    GET key1 3          GET key1(#3) = 7
    GET key4            GET key4 = <NULL>
    GET key2 1          GET key2(#1) = <NULL>

Approaches:
1. A hash map for the latest values plus, per key, a list of (value, version)
   pairs that is sorted by version by construction. A versioned GET binary
   searches that list for the last version <= requested.
   Time: O(1) put/get, O(log v) versioned get, Space: O(total puts).
"""

GET = "GET"
PUT = "PUT"
NULL_STR = "<NULL>"


class Operation:
    def __init__(self, op, key, version=""):
        self.op = op
        self.k = key
        self.version = version


class Value:
    def __init__(self, val, version):
        self.val = val
        self.version = version


class KVStore:
    def __init__(self):
        self.m = {}
        self.versioned_m = {}
        self.version = 1

    def put(self, k, v):
        self.m[k] = v
        ver = self.version
        self.version += 1
        self.versioned_m.setdefault(k, []).append(Value(v, ver))
        print("%s(#%d) %s = %d" % (PUT, ver, k, v))
        return ver

    def get(self, k, version=None):
        """Latest value if version is None, else the value as of that version."""
        if version is None:
            res = str(self.m[k]) if k in self.m else NULL_STR
            print("%s %s = %s" % (GET, k, res))
            return res

        res = NULL_STR
        if k in self.versioned_m:
            idx = self.search(self.versioned_m[k], version)
            if idx != -1:
                res = str(self.versioned_m[k][idx].val)
        print("%s %s(#%d) = %s" % (GET, k, version, res))
        return res

    @staticmethod
    def search(vals, version):
        """Index of the last entry with entry.version <= version, or -1."""
        l, r = 0, len(vals) - 1
        res = -1
        while l <= r:
            m = l + (r - l) // 2
            if vals[m].version == version:
                return m
            if vals[m].version < version:
                res = m
                l = m + 1
            else:
                r = m - 1
        return res


def parse_stdin(lines):
    ops = []
    for line in lines:
        parts = line.split()
        if not parts:
            continue
        parts += [""] * (3 - len(parts))
        ops.append(Operation(parts[0], parts[1], parts[2]))
    return ops


def execute(operations):
    kv = KVStore()
    for operation in operations:
        if operation.op == PUT:
            kv.put(operation.k, int(operation.version))
        elif operation.op == GET:
            if not operation.version:
                kv.get(operation.k)
            else:
                kv.get(operation.k, int(operation.version))


if __name__ == "__main__":
    import contextlib
    import io

    script = [
        "PUT key1 5", "PUT key2 6", "GET key1", "GET key1 1", "GET key2 2",
        "PUT key1 7", "GET key1 1", "GET key1 2", "GET key1 3", "GET key4",
        "GET key1 4", "GET key2 1",
    ]
    expected = [
        "PUT(#1) key1 = 5",
        "PUT(#2) key2 = 6",
        "GET key1 = 5",
        "GET key1(#1) = 5",
        "GET key2(#2) = 6",
        "PUT(#3) key1 = 7",
        "GET key1(#1) = 5",
        "GET key1(#2) = 5",
        "GET key1(#3) = 7",
        "GET key4 = <NULL>",
        "GET key1(#4) = 7",
        "GET key2(#1) = <NULL>",
    ]
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        execute(parse_stdin(script))
    assert buf.getvalue().splitlines() == expected

    with contextlib.redirect_stdout(io.StringIO()):
        kv = KVStore()
        assert kv.put("key1", 5) == 1
        assert kv.put("key2", 6) == 2
        assert kv.get("key2", 2) == "6"
        assert kv.get("key2", 1) == "<NULL>"
        assert kv.get("key1") == "5"
        assert kv.get("nope") == "<NULL>"
        kv.put("key1", 7)
        assert kv.get("key1") == "7"

    print("All tests passed.")
