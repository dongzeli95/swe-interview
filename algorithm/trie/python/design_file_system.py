"""
LeetCode 1166: Design File System
https://leetcode.com/problems/design-file-system/

Design a file system that lets you create new paths and associate them with
different values. A path is one or more strings concatenated: each is "/"
followed by one or more lowercase letters. Implement:
    - createPath(path, value): creates a new path and associates the value with
      it. Returns True if created; False if the path already exists or its
      parent path does not exist.
    - get(path): returns the value associated with the path, or -1 if the path
      does not exist.

Ex1:
Input: createPath("/a", 1), get("/a")
Output: True, 1

Ex2:
Input: createPath("/leet", 1), createPath("/leet/code", 2), get("/leet/code"),
       createPath("/c/d", 1), get("/c")
Output: True, True, 2, False, -1

Approaches:
    1. Trie of path components. createPath / get: Time: O(T) where T is the
       number of components in the path. Space: O(T) per unique path stored.
"""

from typing import Dict, List


class TrieNode:
    __slots__ = ("child", "isFile", "content")

    def __init__(self) -> None:
        self.child: Dict[str, "TrieNode"] = {}
        self.isFile: bool = False
        self.content: int = -1


# Time: O(T) to add a path to the trie if it contains T components
# Space: O(T) for each unique path.
class FileSystem:
    def __init__(self) -> None:
        self.root: TrieNode = TrieNode()

    def _split(self, path: str) -> List[str]:
        result: List[str] = []
        cur = ""
        # Skip the leading '/'; mirror the C++ loop starting at index 1.
        for i in range(1, len(path)):
            c = path[i]
            if c == '/':
                result.append(cur)
                cur = ""
            else:
                cur += c
        result.append(cur)
        return result

    def _insert(self, path: List[str], value: int) -> bool:
        n = len(path)
        cur = self.root
        for i in range(n):
            if path[i] not in cur.child:
                if i != n - 1:
                    return False
                cur.child[path[i]] = TrieNode()
            else:
                if i == n - 1:
                    return False  # the path already exists
            cur = cur.child[path[i]]
        cur.isFile = True
        cur.content = value
        return True

    def _find(self, path: List[str]) -> int:
        cur = self.root
        for comp in path:
            if comp not in cur.child:
                return -1
            cur = cur.child[comp]
        return cur.content

    def create(self, path: str, value: int) -> bool:
        p = self._split(path)
        return self._insert(p, value)

    # LeetCode's official signature is `createPath`; alias for API parity.
    def createPath(self, path: str, value: int) -> bool:
        return self.create(path, value)

    def get(self, path: str) -> int:
        p = self._split(path)
        return self._find(p)


if __name__ == "__main__":
    fs = FileSystem()
    assert fs.createPath("/a", 1) is True
    assert fs.get("/a") == 1

    fs = FileSystem()
    assert fs.createPath("/leet", 1) is True
    assert fs.createPath("/leet/code", 2) is True
    assert fs.get("/leet/code") == 2
    assert fs.createPath("/c/d", 1) is False
    assert fs.get("/c") == -1
    assert fs.createPath("/leet", 5) is False
    print("All tests passed.")
