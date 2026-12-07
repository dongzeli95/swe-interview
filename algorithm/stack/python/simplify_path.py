"""
LeetCode 71: Simplify Path
https://leetcode.com/problems/simplify-path/

Given a string path (Unix-style absolute path), return the simplified canonical path.
Rules:
    - '.'  refers to the current directory (skip)
    - '..' refers to the parent directory (pop)
    - multiple consecutive '/' are treated as a single '/'
    - anything else (including '...') is a valid file/directory name.

Ex1:
Input: path = "/home/"
Output: "/home"

Ex2:
Input: path = "/../"
Output: "/"

Ex3:
Input: path = "/home//foo/"
Output: "/home/foo"

Approaches:
    1. simplifyPath: Split path by '/' and use a stack. Time: O(n), Space: O(n).
"""

from typing import List


# Time: O(n), Space: O(n)
def simplifyPath(path: str) -> str:
    if not path:
        return ""

    st: List[str] = []
    for token in path.split('/'):
        if token == "" or token == ".":
            continue
        if token == "..":
            if st:
                st.pop()
        else:
            st.append(token)

    return "/" + "/".join(st)


if __name__ == "__main__":
    assert simplifyPath("/home/") == "/home"
    assert simplifyPath("/../") == "/"
    assert simplifyPath("/home//foo/") == "/home/foo"
    assert simplifyPath("/a/./b/../../c/") == "/c"
    print("All tests passed.")
