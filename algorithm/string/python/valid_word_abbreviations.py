"""
LeetCode 408: Valid Word Abbreviation
https://leetcode.com/problems/valid-word-abbreviation/

A string can be abbreviated by replacing any number of non-adjacent, non-empty
substrings with their lengths. The lengths should not have leading zeros.

Given a string `word` and an abbreviation `abbr`, return whether the string
matches the given abbreviation.

Ex1:
Input: word = "internationalization", abbr = "i12iz4n"
Output: true

Ex2:
Input: word = "apple", abbr = "a2e"
Output: false

Approaches:
    1. Two-pointer scan (isValid): walk both strings with pointers i (abbr) and
       j (word). When a digit run starts in abbr, parse the integer and jump j
       forward. Reject leading zeros. Otherwise compare characters one-to-one.
       Time: O(m + n), Space: O(1) extra (ignoring the parsed number substring).
"""

def isnum(c: str) -> bool:
    return '0' <= c <= '9'


def isValid(abbreviation: str, word: str) -> bool:
    m = len(word)
    n = len(abbreviation)
    if n > m:
        return False

    i = 0
    j = 0
    while i < n:
        if j >= m:
            return False

        if isnum(abbreviation[i]):
            if abbreviation[i] == '0':
                return False

            idx = i + 1
            while idx < n and isnum(abbreviation[idx]):
                idx += 1

            num = int(abbreviation[i:idx])
            i = idx
            j += num

        if (i >= n and j < m) or (i < n and j >= m):
            return False

        if i >= n and j >= m and i - n != j - m:
            return False

        if j < m and i < n and word[j] != abbreviation[i]:
            return False

        i += 1
        j += 1

    if j < m:
        return False

    return True


if __name__ == "__main__":
    # Note: isValid takes (abbreviation, word).
    # "s10n" ("s ubstitutio n"), "sub4u4" ("sub stit u tion"), "12", "su3i1u2on"
    for abbr in ("s10n", "12", "sub4u4", "su3i1u2on", "substitution"):
        assert isValid(abbr, "substitution") is True
    for abbr in ("s55n", "s010n", "s0ubstitution"):
        assert isValid(abbr, "substitution") is False

    assert isValid("i12iz4n", "internationalization") is True
    assert isValid("a2e", "apple") is False
    print("All tests passed.")
