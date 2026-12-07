"""
LeetCode 150: Evaluate Reverse Polish Notation
https://leetcode.com/problems/evaluate-reverse-polish-notation/

You are given an array of strings tokens that represents an arithmetic
expression in Reverse Polish Notation. Evaluate the expression and return an
integer. Valid operators are '+', '-', '*', '/'. Each operand may be an
integer or another expression. Division truncates toward zero; there is no
division by zero; all intermediate values fit in 32 bits.

Ex1:
Input: tokens = ["2","1","+","3","*"]
Output: 9
Explanation: ((2 + 1) * 3) = 9

Ex2:
Input: tokens = ["4","13","5","/","+"]
Output: 6
Explanation: (4 + (13 / 5)) = 6

Ex3:
Input: tokens = ["10","6","9","3","+","-11","*","/","*","17","+","5","+"]
Output: 22

Approaches:
    1. evalRPN: Stack of operands; apply each operator to the top two.
       Time: O(n), Space: O(n).
"""

from collections import deque

def isOperator(str):
    return str == '+' or str == '-' or str == '*' or str == '/'

def evalRPN(tokens):
    if len(tokens) == 0:
        return 0

    st = deque()
    for t in tokens:
        if isOperator(t) == False:
            st.append(int(t))
            continue

        n2 = st.pop()
        n1 = st.pop()
        if t == '+':
            st.append(n1+n2)
        elif t == '-':
            st.append(n1-n2)
        elif t == '*':
            st.append(n1*n2)
        elif t == '/':
            st.append(int(n1/n2))

    return st.pop()


if __name__ == "__main__":
    assert evalRPN(["2", "1", "+", "3", "*"]) == 9
    assert evalRPN(["4", "13", "5", "/", "+"]) == 6
    assert evalRPN(["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]) == 22
    print("All tests passed.")
