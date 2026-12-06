// https://leetcode.com/problems/evaluate-reverse-polish-notation/

// You are given an array of strings tokens that represents an arithmetic expression in a Reverse Polish Notation.

// Evaluate the expression. Return an integer that represents the value of the expression.

// Note that:

// The valid operators are '+', '-', '*', and '/'.
// Each operand may be an integer or another expression.
// The division between two integers always truncates toward zero.
// There will not be any division by zero.
// The input represents a valid arithmetic expression in a reverse polish notation.
// The answer and all the intermediate calculations can be represented in a 32-bit integer.

// Ex1:
// Input: tokens = ["2","1","+","3","*"]
// Output: 9
// Explanation: ((2 + 1) * 3) = 9

// Ex2:
// Input: tokens = ["4","13","5","/","+"]
// Output: 6
// Explanation: (4 + (13 / 5)) = 6

// Ex3:
// Input: tokens = ["10","6","9","3","+","-11","*","/","*","17","+","5","+"]
// Output: 22
// Explanation: ((10 * (6 / ((9 + 3) * -11))) + 17) + 5
// = ((10 * (6 / (12 * -11))) + 17) + 5
// = ((10 * (6 / -132)) + 17) + 5
// = ((10 * 0) + 17) + 5
// = (0 + 17) + 5
// = 17 + 5
// = 22


#include <vector>
#include <string>
#include <stack>
#include <iostream>
#include <cassert>

using namespace std;

bool isOperator(const string& s) {
    return s == "+" || s == "-" || s == "*" || s == "/";
}

// Time: O(n), Space: O(n)
int evalRPN(vector<string>& tokens) {
    if (tokens.empty()) {
        return 0;
    }

    stack<int> st;
    for (const string& t : tokens) {
        if (!isOperator(t)) {
            st.push(stoi(t));
            continue;
        }

        int n2 = st.top(); st.pop();
        int n1 = st.top(); st.pop();
        if (t == "+") {
            st.push(n1 + n2);
        } else if (t == "-") {
            st.push(n1 - n2);
        } else if (t == "*") {
            st.push(n1 * n2);
        } else {
            st.push(n1 / n2);  // truncates toward zero
        }
    }
    return st.top();
}

int main() {
    vector<string> tokens = {"2", "1", "+", "3", "*"};
    assert(evalRPN(tokens) == 9);

    tokens = {"4", "13", "5", "/", "+"};
    assert(evalRPN(tokens) == 6);

    tokens = {"10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"};
    assert(evalRPN(tokens) == 22);

    cout << "All tests passed!" << endl;
    return 0;
}
