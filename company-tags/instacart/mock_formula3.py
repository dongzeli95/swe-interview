"""
Instacart: Formula Calculation (spreadsheet-style variable resolution)

Given a target variable and a list of formulas "LHS = RHS", compute the value
of the target. The RHS is a single variable/number or a chain of variables and
numbers joined with '+' and '-'. Every variable that is used is expected to
have a formula, but a formula may be missing or the formulas may be cyclic, in
which case the answer is "IMPOSSIBLE".

    ["T1 = 1", "T2 = T3", "T3 = T1"], T2                      -> 1
    ["T1 = 1", "T2 = 2 + T4", "T3 = T1 - 4", "T4 = T1 + T3"]  -> T2=0, T3=-3, T4=-2
    ["T1 = 4", "T1 = 2 + T2"], T2   (T2 has no formula)       -> IMPOSSIBLE
    ["T1 = T2", "T2 = T1"], T2      (cycle)                   -> IMPOSSIBLE

Approaches:
1. Top-down DFS with memoisation: resolve a variable by evaluating its token
   list left to right with a running sign; numbers return directly, a missing
   formula returns IMPOSSIBLE, a variable already on the current path signals
   a cycle, and finished values are cached.
   Time: O(V + E), Space: O(V + E).

(The sibling files mock_formula.cpp, mock_formula2.cpp, formula_calculation*.cpp
and mock_expression.cpp are earlier / partial versions of the same exercise.)
"""

IMPOSSIBLE = "IMPOSSIBLE"


def _is_number(token):
    return token[0].isdigit()


class ExpressionCalculator:
    def __init__(self, expressions):
        self.expressions = list(expressions)
        self.graph = {}
        self._construct_graph()

    @staticmethod
    def _split(rhs):
        """'2 + T4' -> ['2', '+', 'T4'] (whitespace separated tokens)."""
        return rhs.split()

    def _construct_graph(self):
        for exp in self.expressions:
            left, right = exp.split("=", 1)
            self.graph[left.strip()] = self._split(right)

    def _dfs(self, curr, visiting, cache):
        if _is_number(curr):
            return curr
        if curr not in self.graph:
            return IMPOSSIBLE  # no formula for this variable
        tokens = self.graph[curr]
        if len(tokens) == 1 and _is_number(tokens[0]):
            return tokens[0]
        if curr in cache:
            return cache[curr]
        if curr in visiting:
            return IMPOSSIBLE  # cycle

        visiting.add(curr)
        total = 0
        sign = 1
        for token in tokens:
            if token == "+":
                sign = 1
            elif token == "-":
                sign = -1
            else:
                val = self._dfs(token, visiting, cache)
                if val == IMPOSSIBLE:
                    return IMPOSSIBLE
                total += sign * int(val)

        cache[curr] = str(total)
        return cache[curr]

    def cal(self, target):
        return self._dfs(target, set(), {})


def solve(target, expressions):
    return ExpressionCalculator(expressions).cal(target)


if __name__ == "__main__":
    assert solve("T2", ["T1 = 4", "T1 = 2 + T2"]) == "IMPOSSIBLE"
    assert solve("T2", ["T1 = T2", "T2 = T1"]) == "IMPOSSIBLE"
    assert solve("T2", ["T1 = 1", "T2 = T3", "T3 = T1"]) == "1"

    formulas = ["T1 = 1", "T2 = 2 + T4", "T3 = T1 - 4", "T4 = T1 + T3"]
    assert solve("T2", formulas) == "0"
    assert solve("T3", formulas) == "-3"
    assert solve("T4", formulas) == "-2"

    chain = [
        "X6 = 36", "X1 = X9", "X10 = X7", "X7 = X2", "X4 = X9",
        "X2 = X6", "X3 = X6", "X5 = X2", "X9 = X8", "X8 = 63",
    ]
    assert solve("X10", chain) == "36"
    assert solve("T4", ["T1 = T3", "T3 = 2", "T4 = T1"]) == "2"

    print("All tests passed.")
