"""Cross-check per-root totals against leaf counts, including incomplete runs."""
import sys

roots = {}
leaves = 0
total = 0
with open(sys.argv[1], encoding='ascii') as stream:
    for line in stream:
        fields = line.split()
        if fields[0] == 'root':
            x, count = map(int, fields[1:])
            assert x not in roots and 0 <= count <= 2**8 * 3**7
            roots[x] = count
        elif fields[0].startswith('mass='):
            reported = int(fields[0].split('=')[1])
        elif fields[0] != 'bad':
            b, t, size = map(int, fields)
            assert 6 <= b <= 14 and 5 <= t <= 12 and size > 0
            leaves += size
            total += size * 2**(14-b) * 3**(12-t)
assert __debug__
assert set(roots) == {n for n in range(1000, 1000+64*243) if n%4 == 3 and n%3}
assert total == sum(roots.values()) == reported
target = 2**14 * 3**12 // 6
print('roots', len(roots), 'complete', sum(v == 2**8*3**7 for v in roots.values()))
print('leaves', leaves, 'mass', total, 'missing', target-total)
sys.exit(int(total != target))
