"""
LeetCode 921: Minimum Add to Make Parentheses Valid
https://leetcode.com/problems/minimum-add-to-make-parentheses-valid/

A parentheses string is valid if it is empty, or can be written as AB (A and B
valid), or (A) where A is valid. Given a parentheses string s, in one move you
can insert a parenthesis at any position. Return the minimum number of moves
required to make s valid.

Ex1:
Input: s = "())"
Output: 1

Ex2:
Input: s = "((("
Output: 3

Approaches:
    1. minAddToMakeValid: Stack-based scan. Time: O(N), Space: O(N).
    2. minAddToMakeValid2: Two counters (left/right) without a stack. Time: O(N), Space: O(1).
"""

# Time: O(N), Space: O(N)
def minAddToMakeValid(s: str) -> int:
    if not s:
        return 0

    st = []
    for ch in s:
        if ch == '(':
            st.append(ch)
        else:
            if st and st[-1] == '(':
                st.pop()
            else:
                st.append(ch)

    return len(st)


# Time: O(N), Space: O(1)
def minAddToMakeValid2(s: str) -> int:
    if not s:
        return 0

    left, right = 0, 0
    for ch in s:
        if ch == '(':
            left += 1
        else:
            if left > 0:
                left -= 1
            else:
                right += 1

    return left + right


if __name__ == "__main__":
    for f in (minAddToMakeValid, minAddToMakeValid2):
        assert f("()") == 0
        assert f("())") == 1
        assert f("(((") == 3
        assert f(")))(((") == 6
    print("All tests passed.")
