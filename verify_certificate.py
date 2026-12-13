"""Exact local tables and a finite glide-grid branch search."""
import sys
from itertools import combinations, product

if not __debug__:
    sys.exit('Refusing optimized Python; assertions are required.')


def dot(left, right):
    return (left & right).bit_count() % 2


def homology():
    for total in range(4):
        for length in range(1, 9):
            for counts in product(range(length + 1), repeat=3):
                if sum(counts) > length:
                    continue
                basis = [index for index, count in enumerate(counts, 1) for _ in range(count)]
                value = 0
                for item in basis:
                    value ^= item
                if value != total or any(dot(left, right) for left, right in combinations(basis, 2)):
                    continue
                if total in (1, 2):
                    assert basis == [total]
                elif total == 0:
                    assert not (counts[0] or counts[1])
                else:
                    assert counts[0] == counts[1] <= 1


def separates(mask, first, second):
    return ((mask >> first) ^ (mask >> second)) & 1


def diamonds(size):
    tested = 0
    for assignment in product(range(4), repeat=size):
        if len(set(assignment)) < 4:
            continue
        base, left, right, outside = [sum(1 << index for index, group in enumerate(assignment)
                                         if group == target) for target in range(4)]
        assert (base | left | right | outside) == (1 << size) - 1
        for first, second in combinations(range(size), 2):
            value = sum(sign * separates(mask, first, second) for sign, mask in (
                (1, base | left), (1, base | right), (-1, base), (-1, base | left | right)))
            assert value == 2 * ({assignment[first], assignment[second]} == {1, 2})
        tested += 1
    return tested


def glide_search(size, half_period):
    full = (1 << size) - 1
    vertical = (2, 3, 1, 5, 4, 6)
    all_bits = full | (7 << size)
    def extend(states):
        if len(states) == half_period:
            if states[-1] != (0 if half_period % 2 == 0 else full):
                return
            horizontal = states + [full ^ part for part in reversed(states)]
            def label(column, row):
                return horizontal[column % len(horizontal)] | (vertical[row % 6] << size)
            labels = set()
            for column, row in product(range(len(horizontal)), range(3)):
                current = label(column, row)
                assert label(-1 - column, row + 3) == all_bits ^ current
                assert current not in (0, all_bits)
                labels.add(min(current, current ^ all_bits))
                for step in (-1, 1):
                    across = label(column + step, row)
                    along = label(column, row + step)
                    assert (current ^ across) & (current ^ along) == 0
                    assert (across | current) in (across, current)
                    assert (along | current) in (along, current)
            assert len(labels) < 3 * len(horizontal)
            for extreme in (0, full):
                positions = [index for index, part in enumerate(horizontal) if part == extreme]
                assert len(positions) >= 2 and len({index % 2 for index in positions}) == 1
            small = label(0, 0) ^ full
            large = label(1, 0)
            upper = label(1, 1)
            assert small != large and small & large == small
            assert upper & small == small and upper != small
            assert (upper ^ small) & full and (upper ^ small) & ~full
            yield horizontal
            return
        for new in range(full + 1):
            if new in states:
                continue
            old = states[-1]
            if (old | new) == (old if len(states) % 2 else new):
                yield from extend(states + [new])
    yield from extend([full])


def main():
    homology()
    print('Mod-two disjoint strip class tables through multiplicity 8: PASS')
    print(sum(diamonds(size) for size in range(4, 8)), 'ordered CMI diamonds: PASS')
    hits = 0
    for size in range(2, 6):
        for half in range(3, 7):
            hits += sum(1 for _ in glide_search(size, half))
    print(hits, 'glide words tested; all repeat labels and fail full incidence')
    assert hits > 0
    print('Finite checks passed. See Proof.md for the unrestricted arguments.')


if __name__ == '__main__':
    main()
