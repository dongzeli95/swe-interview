"""
Group Anagrams
https://leetcode.com/problems/group-anagrams/

Given a list of words, efficiently group all anagrams together. Groups and the
words inside them may be returned in any order.

Ex1:
Input: ["CARS", "REPAID", "DUES", "NOSE", "ARCS", "PAIRED", "USED", "ONES"]
Output: [["CARS","ARCS"], ["REPAID","PAIRED"], ["DUES","USED"], ["NOSE","ONES"]]

Ex2:
Input: [""]
Output: [[""]]

Approaches:
    1. Hash by character-count signature (encoded string of char + count for
       a-z, A-Z). Time: O(N * K) where N = number of words, K = max word
       length. Space: O(N * K) for the hash map storing words by signature.
"""
from collections import defaultdict
from typing import List


def encodeStr(s: str) -> str:
    m = defaultdict(int)
    for c in s:
        m[c] += 1

    res = []
    for i in range(26):
        c = chr(i + ord('a'))
        if c not in m:
            continue
        res.append(c)
        res.append(str(m[c]))

    for i in range(26):
        c = chr(i + ord('A'))
        if c not in m:
            continue
        res.append(c)
        res.append(str(m[c]))

    return ''.join(res)


def groupAnagrams(strs: List[str]) -> List[List[str]]:
    if not strs:
        return []

    anagramMap = defaultdict(list)
    for s in strs:
        h = encodeStr(s)
        anagramMap[h].append(s)

    return [group for group in anagramMap.values()]


if __name__ == "__main__":
    input_words = ["CARS", "REPAID", "DUES", "NOSE", "SIGNED", "LANE", "PAIRED",
                   "ARCS", "GRAB", "USED", "ONES", "BRAG", "SUED", "LEAN",
                   "SCAR", "DESIGN"]
    expected_output = [
        ["CARS", "ARCS", "SCAR"],
        ["REPAID", "PAIRED"],
        ["DUES", "USED", "SUED"],
        ["NOSE", "ONES"],
        ["SIGNED", "DESIGN"],
        ["LANE", "LEAN"],
        ["GRAB", "BRAG"],
    ]

    result = groupAnagrams(input_words)
    assert sorted(sorted(g) for g in result) == sorted(sorted(g) for g in expected_output)
    assert groupAnagrams([""]) == [[""]]
    assert groupAnagrams([]) == []
    print("All tests passed.")
