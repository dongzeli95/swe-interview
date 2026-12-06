"""
DoorDash: Nearest City Sharing a Coordinate

Cities are given by aligned arrays names, x, y (unique names, unique
coordinates). For each queried city, return the name of the nearest other city
that shares its x or its y coordinate (Manhattan distance, which then equals
the difference along the other axis). Return "NONE" if there is none. On a tie
the alphabetically smaller name wins.

    names = [city1, city2, city3, city4]
    x = [1, 1, 2, 3], y = [1, 5, 3, 1]
    queries = all four  ->  [city4, city1, NONE, city1]

Approaches:
1. Group cities by x (sorted by y) and by y (sorted by x). For a query,
   binary search its coordinate in the same-x list and the same-y list and
   compare the left and right neighbours.
   Time: O(N log N) build + O(Q log N) queries, Space: O(N).
"""
import bisect
from collections import defaultdict


class NearestCity:
    def get_nearest_cities(self, names, x, y, queries):
        same_x = defaultdict(list)  # x -> sorted [(y, name)]
        same_y = defaultdict(list)  # y -> sorted [(x, name)]
        name_to_xy = {}
        for name, cx, cy in zip(names, x, y):
            same_x[cx].append((cy, name))
            same_y[cy].append((cx, name))
            name_to_xy[name] = (cx, cy)
        for lst in list(same_x.values()) + list(same_y.values()):
            lst.sort()

        res = []
        for q in queries:
            qx, qy = name_to_xy[q]
            best = [float("inf"), "NONE"]
            self._update(same_x[qx], qy, best)
            self._update(same_y[qy], qx, best)
            res.append(best[1])
        return res

    @staticmethod
    def _update(cities, coord, best):
        """cities: sorted [(coord, name)] containing the queried city itself."""
        # Strictly smaller neighbour and strictly larger neighbour.
        lo = bisect.bisect_left(cities, (coord, ""))
        hi = bisect.bisect_right(cities, (coord, chr(0x10FFFF)))
        candidates = []
        if lo > 0:
            candidates.append(cities[lo - 1])
        if hi < len(cities):
            candidates.append(cities[hi])
        for c, name in candidates:
            dist = abs(c - coord)
            if dist < best[0] or (dist == best[0] and name < best[1]):
                best[0], best[1] = dist, name


if __name__ == "__main__":
    solver = NearestCity()

    names = ["city1", "city2", "city3", "city4"]
    res = solver.get_nearest_cities(names, [1, 1, 2, 3], [1, 5, 3, 1], names)
    assert res == ["city4", "city1", "NONE", "city1"]

    names = ["alpha", "beta", "gamma", "delta"]
    res = solver.get_nearest_cities(names, [0, 0, 2, 2], [0, 2, 2, 0], names)
    assert res == ["beta", "alpha", "beta", "alpha"]

    names = ["north", "south", "east", "west", "center"]
    res = solver.get_nearest_cities(names, [5, 5, 10, 0, 5], [10, 5, 5, 5, 6], names)
    assert res == ["center", "center", "south", "south", "south"]

    print("All tests passed.")
