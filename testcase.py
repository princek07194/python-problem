def solve():
    import sys
    sys.setrecursionlimit(10000)
    n = int(sys.stdin.readline().strip())

    recipes = {}
    for _ in range(n):
        line = sys.stdin.readline().strip()
        potion, rhs = line.split("=")
        ingredients = rhs.split("+")
        potion = potion.strip()
        ingredients = [ing.strip() for ing in ingredients]
        if potion not in recipes:
            recipes[potion] = []
        recipes[potion].append(ingredients)

    target = sys.stdin.readline().strip()

    memo = {}

    def min_cost(p):
        if p in memo:
            return memo[p]
        if p not in recipes:  # base ingredient
            memo[p] = 0
            return 0
        best = float("inf")
        for ing_list in recipes[p]:
            cost = len(ing_list) - 1  # orb cost for combining
            for ing in ing_list:
                cost += min_cost(ing)
            best = min(best, cost)
        memo[p] = best
        return best

    print(min_cost(target))
dict