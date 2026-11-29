"""Cross-check the joint finite exploration against complete graph enumeration.
Top labels n and n+1 are conditioned to miss each other. Counts exclude both starts.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import comb, prod


def graph_law(n, d):
    domains = [range(min(j - 1, n - 1)) for j in range(2, n + 2)]
    ways = Counter()
    for slots in product(*(domain for domain in domains for _ in range(d))):
        reach = [0, 1]
        for j in range(2, n + 2):
            mask = (1 << (j - 1)) if j < n else 0
            for v in slots[(j - 2) * d:(j - 1) * d]:
                mask |= reach[v + 1]
            reach.append(mask)
        left, right = reach[n:]
        ways[left.bit_count(), right.bit_count(), (left | right).bit_count()] += 1
    total = sum(ways.values())
    return {x: Fraction(v, total) for x,v in ways.items()}, total


def frontier_law(n, d):
    # The three coordinates count arrows tagged red only, blue only and both.
    @lru_cache(None)
    def visit(k, pools):
        if k == 0:
            return {(0, 0, 0): Fraction(1)}
        law = Counter()
        for hits in product(*(range(m + 1) for m in pools)):
            prob = prod(Fraction(comb(m, z) * (k - 1)**(m - z), k**m)
                        for m,z in zip(pools, hits))
            if not prob:
                continue
            red = bool(hits[0] or hits[2])
            blue = bool(hits[1] or hits[2])
            add = (int(red), int(blue), int(red or blue))
            rest = [m - z for m,z in zip(pools,hits)]
            if (red or blue) and k > 1:
                rest[2 if red and blue else (0 if red else 1)] += d
            for future, weight in visit(k - 1, tuple(rest)).items():
                law[tuple(a+b for a,b in zip(add,future))] += prob * weight
        return dict(law)
    return visit(n - 1, (d,d,0))


if __name__ == '__main__':
    for n,d in ((4,2),(5,2),(4,3)):
        brute, count = graph_law(n,d)
        chain = frontier_law(n,d)
        if brute != chain or sum(chain.values()) != 1:
            raise ValueError('Joint law mismatch')
        print(f'n={n} d={d}: {count} equiprobable graphs and {len(chain)} joint count outcomes match exactly.')
    print('PASS: finite joint laws only.')
