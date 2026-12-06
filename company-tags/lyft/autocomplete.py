"""
Lyft: Search Suggestions System (autocomplete over a product trie)

Related to LeetCode 1268. Given a list of products, build a trie; for each
query string return the products that start with it, in lexicographic order.

    products = [mobile, mouse, moneypot, monitor, mousepad]
    queries  = [mo, mon]   -> [[mobile, moneypot, monitor, mouse, mousepad],
                               [moneypot, monitor]]
    queries  = [hi] on [havana] -> [[]]

Note: the LeetCode version suggests at most three names after every typed
character; the C++ original instead returns every product with the query as
prefix for each whole query string, and so does this port. Pass limit=3 to
suggested_products to get only the three smallest names.

Approaches:
1. Trie with 26 children per node. Insert every product; for a query walk to
   the prefix node and DFS children in alphabetical order, collecting words.
   Time: O(M) to build (M = total characters) + O(L + output) per query,
   Space: O(26 * nodes).
"""


class TrieNode:
    def __init__(self):
        self.is_word = False
        self.val = ""
        self.children = [None] * 26


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def add_product(self, p):
        cur = self.root
        for ch in p:
            idx = ord(ch) - ord("a")
            if cur.children[idx] is None:
                cur.children[idx] = TrieNode()
            cur = cur.children[idx]
        cur.is_word = True
        cur.val = p

    def _dfs(self, node, res, limit):
        if limit is not None and len(res) >= limit:
            return
        if node.is_word:
            res.append(node.val)
        for child in node.children:
            if child is not None:
                self._dfs(child, res, limit)

    def search_words(self, prefix, limit=None):
        cur = self.root
        for ch in prefix:
            cur = cur.children[ord(ch) - ord("a")]
            if cur is None:
                return []
        res = []
        self._dfs(cur, res, limit)
        return res


def suggested_products(products, search_words, limit=None):
    if not products or not search_words:
        return []
    trie = Trie()
    for p in products:
        trie.add_product(p)
    return [trie.search_words(w, limit) for w in search_words]


def parse_stdin(lines):
    """Input format: n, n product lines, m, m query lines."""
    it = iter(lines)
    n = int(next(it))
    products = [next(it).strip() for _ in range(n)]
    m = int(next(it))
    queries = [next(it).strip() for _ in range(m)]
    return products, queries


if __name__ == "__main__":
    products = ["mobile", "mouse", "moneypot", "monitor", "mousepad"]
    res = suggested_products(products, ["mo", "mon", "mou"])
    assert res == [
        ["mobile", "moneypot", "monitor", "mouse", "mousepad"],
        ["moneypot", "monitor"],
        ["mouse", "mousepad"],
    ]
    assert suggested_products(products, ["mo"], limit=3) == [["mobile", "moneypot", "monitor"]]
    assert suggested_products(["havana"], ["hi"]) == [[]]
    assert suggested_products([], ["a"]) == []
    assert parse_stdin(["3", "mobile", "mouse", "moneypot", "2", "mo", "mou"]) == (
        ["mobile", "mouse", "moneypot"],
        ["mo", "mou"],
    )
    print("All tests passed.")
