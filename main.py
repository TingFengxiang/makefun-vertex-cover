"""Minimum vertex cover: exact bounded search with matching lower bound.

Grading reads /input/<id>.in and writes /output/<id>.out; stdin/stdout
are only a local-preview fallback.
"""
import os
import sys

sys.setrecursionlimit(10000)


def lowest_bit(mask):
    return (mask & -mask).bit_length() - 1


def min_cover(n, edges):
    adj = [0] * n
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    best = [n]

    def matching_bound(alive):
        # greedy maximal matching size: a lower bound on extra cover vertices
        bound = 0
        used = 0
        rest = alive
        while rest:
            v = lowest_bit(rest)
            rest &= rest - 1
            neighbours = adj[v] & alive & ~used
            if neighbours and not (used >> v) & 1:
                u = lowest_bit(neighbours)
                bound += 1
                used |= 1 << v | 1 << u
        return bound

    def search(alive, chosen):
        if chosen + matching_bound(alive) >= best[0]:
            return
        # branch on the max-degree vertex: take it, or take all its neighbours
        pivot = -1
        pivot_degree = 0
        rest = alive
        while rest:
            x = lowest_bit(rest)
            rest &= rest - 1
            degree = bin(adj[x] & alive).count('1')
            if degree > pivot_degree:
                pivot_degree = degree
                pivot = x
        if pivot_degree == 0:
            best[0] = min(best[0], chosen)
            return
        search(alive & ~(1 << pivot), chosen + 1)
        search(alive & ~adj[pivot], chosen + pivot_degree)

    search((1 << n) - 1, 0)
    return best[0]


def solve(data):
    tokens = iter(data.split())
    cases = int(next(tokens))
    answers = []
    for _ in range(cases):
        n = int(next(tokens))
        m = int(next(tokens))
        edges = [(int(next(tokens)), int(next(tokens))) for _ in range(m)]
        answers.append(str(min_cover(n, edges)))
    return '\n'.join(answers)


def run():
    try:
        names = [n for n in sorted(os.listdir('/input')) if n.endswith('.in')]
    except OSError:
        names = []
    if names:
        with open(os.path.join('/input', names[0]), encoding='utf-8') as f:
            result = solve(f.read())
        os.makedirs('/output', exist_ok=True)
        with open(os.path.join('/output', names[0][:-3] + '.out'), 'w', encoding='utf-8') as f:
            f.write(result + '\n')
    else:
        print(solve(sys.stdin.read()))


if __name__ == '__main__':
    run()
