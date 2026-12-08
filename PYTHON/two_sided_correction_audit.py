"""Exact finite-cap comparison of two different path objectives.

This is not a test of the existence or behavior of a divergent orbit.
"""
from collections import deque
from fractions import Fraction
import json


def audit(cap=100_000):
    vertices = {x for x in range(5, cap + 1, 2) if x % 3}
    outgoing = {}
    indegree = dict.fromkeys(vertices, 0)
    slope = {x: (Fraction(1), x) for x in vertices}
    correction = {x: (Fraction(1), x) for x in vertices}
    for x in sorted(vertices):
        n = 3 * x + 1
        e = (n & -n).bit_length() - 1
        y = n >> e
        if y in vertices:
            outgoing[x] = (y, e)
            indegree[y] += 1
    queue = deque(x for x in sorted(vertices) if indegree[x] == 0)
    visited = 0
    while queue:
        x = queue.popleft()
        visited += 1
        if x not in outgoing:
            continue
        y, e = outgoing[x]
        slope[y] = min(slope[y], (slope[x][0] * Fraction(2**e, 3), slope[x][1]))
        candidate = (correction[x][0] * Fraction(3*x+1, 3*x), correction[x][1])
        correction[y] = max(correction[y], candidate, key=lambda pair: (pair[0], -pair[1]))
        indegree[y] -= 1
        if not indegree[y]:
            queue.append(y)
    assert visited == len(vertices), 'Finite graph contains a cycle'

    def path(source, target):
        result = [source]
        while result[-1] != target:
            result.append(outgoing[result[-1]][0])
        return result

    disagreements = []
    for y in sorted(vertices):
        a, b = slope[y][1], correction[y][1]
        route = path(b, y)
        if a not in route:
            disagreements.append(y)
    out = dict(cap=cap, vertices=len(vertices), edges=len(outgoing),
               disagreements=len(disagreements))
    if 119 in disagreements:
        a, b = slope[119][1], correction[119][1]
        out['example'] = dict(target=119, min_slope_source=a,
            min_slope=str(slope[119][0]), min_slope_path=path(a,119),
            max_correction_source=b, max_correction=str(correction[119][0]),
            max_correction_path=path(b,119))
    return out


if __name__ == '__main__':
    result = audit()
    assert (result['vertices'], result['edges'], result['disagreements']) == (33332, 27771, 1280)
    assert result['example']['min_slope_source'] == 79
    assert result['example']['max_correction_source'] == 45817
    print(json.dumps(result, indent=2))
