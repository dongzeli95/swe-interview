"""
LeetCode 2115: Find All Possible Recipes from Given Supplies
https://leetcode.com/problems/find-all-possible-recipes-from-given-supplies/

Given recipes[i] with ingredients[i] (ingredients may themselves be recipes) and
the initial supplies (infinite quantity each), return all recipes that can be
created, in any order. Two recipes may contain each other in their ingredients.

Ex1:
Input: recipes = ["bread"], ingredients = [["yeast","flour"]], supplies = ["yeast","flour","corn"]
Output: ["bread"]

Ex2:
Input: recipes = ["bread","sandwich"], ingredients = [["yeast","flour"],["bread","meat"]], supplies = ["yeast","flour","meat"]
Output: ["bread","sandwich"]

Ex3:
Input: recipes = ["bread","sandwich","burger"], ingredients = [["yeast","flour"],["bread","meat"],["sandwich","meat","bread"]], supplies = ["yeast","flour","meat"]
Output: ["bread","sandwich","burger"]

Approaches:
    1. DFS with memoization + cycle detection via a visiting set.
       Time: O(recipes * ingredients), Space: O(recipes * ingredients + supplies).
"""

from typing import Dict, List, Set


def canMake(
    recipe: str,
    graph: Dict[str, List[str]],
    suppliesSet: Set[str],
    recipesSet: Set[str],
    visited: Set[str],
    cache: Dict[str, bool],
) -> bool:
    if recipe in cache:
        return cache[recipe]

    res = True
    for ing in graph[recipe]:
        if ing in suppliesSet:
            continue
        if ing not in recipesSet:
            res = False
            break

        if ing in visited:
            res = False
            break

        visited.add(ing)
        sub = canMake(ing, graph, suppliesSet, recipesSet, visited, cache)
        visited.discard(ing)
        if not sub:
            res = False
            break

    cache[recipe] = res
    return res


def findAllRecipes(
    recipes: List[str],
    ingredients: List[List[str]],
    supplies: List[str],
) -> List[str]:
    n = len(recipes)
    # Build graph
    graph: Dict[str, List[str]] = {}
    recipesSet: Set[str] = set()
    for i in range(n):
        recipe = recipes[i]
        graph[recipe] = ingredients[i]
        recipesSet.add(recipe)

    suppliesSet: Set[str] = set(supplies)

    cache: Dict[str, bool] = {}
    res: List[str] = []
    for i in range(n):
        if recipes[i] in suppliesSet:
            res.append(recipes[i])
            continue

        visited: Set[str] = set()
        visited.add(recipes[i])
        if canMake(recipes[i], graph, suppliesSet, recipesSet, visited, cache):
            res.append(recipes[i])

    return res


if __name__ == "__main__":
    assert findAllRecipes(["bread"], [["yeast", "flour"]], ["yeast", "flour", "corn"]) == ["bread"]
    assert findAllRecipes(
        ["bread", "sandwich"], [["yeast", "flour"], ["bread", "meat"]], ["yeast", "flour", "meat"]
    ) == ["bread", "sandwich"]
    assert findAllRecipes(
        ["bread", "sandwich", "burger"],
        [["yeast", "flour"], ["bread", "meat"], ["sandwich", "meat", "bread"]],
        ["yeast", "flour", "meat"],
    ) == ["bread", "sandwich", "burger"]
    print("All tests passed.")
