"""
itertools: memory-efficient iterator building blocks
=====================================================

The standard-library ``itertools`` module provides fast, composable
functions that produce iterators. Instead of building intermediate lists,
each tool yields values one at a time, which keeps memory use low even
with large (or infinite) sequences.

No external dependencies: ``itertools`` ships with Python.

Syntax overview
---------------
    from itertools import (
        accumulate, chain, combinations, count, cycle, groupby,
        islice, pairwise, permutations, product, repeat, takewhile,
    )

    count(start=0, step=1)          # infinite counter: start, start+step, ...
    cycle(iterable)                 # repeat the items forever
    repeat(value, times=None)       # yield value, optionally a fixed number of times
    chain(*iterables)               # one iterator over several iterables
    islice(iterable, stop)          # first `stop` items (also start/stop/step)
    takewhile(predicate, iterable)  # yield while the predicate stays true
    accumulate(iterable, func=add)  # running totals (or any binary function)
    pairwise(iterable)              # (a, b), (b, c), (c, d), ...  (Python 3.10+)
    product(*iterables, repeat=1)   # cartesian product, like nested loops
    permutations(iterable, r=None)  # ordered arrangements, no repeats
    combinations(iterable, r)       # unordered groups of size r, no repeats
    groupby(iterable, key=None)     # consecutive groups sharing the same key

Practical examples
------------------
Each function below prints its result; the expected output is shown in a
comment next to the ``print`` call. Run this file to see them all:

    python 07-modulos-estandar/itertools_tools.py

Common mistakes
---------------
1. Infinite iterators never end: ``list(count())`` or ``list(cycle("ab"))``
   runs forever and exhausts memory. Always bound them with ``islice``
   or a ``break``.
2. Iterators are single-use: once consumed, a second ``list(...)`` on the
   same iterator returns ``[]``. Recreate it, or store the result in a
   list first if you need it twice.
3. ``groupby`` only groups *consecutive* items with the same key. Sort by
   the key first, otherwise the same key appears in several groups.
4. ``combinations``/``permutations`` grow factorially: 10 items already
   give 3,628,800 permutations. Check the size before materialising.
5. ``islice`` does not support negative indexes or steps, unlike list
   slicing.

© 2026 Wilmer Prada. All rights reserved.
"""

from itertools import (
    accumulate,
    chain,
    combinations,
    count,
    cycle,
    groupby,
    islice,
    pairwise,
    permutations,
    product,
    repeat,
    takewhile,
)


def infinite_iterators_bounded() -> None:
    """count, cycle and repeat are infinite: always bound them."""
    # Even numbers starting at 10, take the first five.
    print(list(islice(count(10, 2), 5)))  # [10, 12, 14, 16, 18]
    # Cycle through traffic-light colours for seven steps.
    print(list(islice(cycle(["red", "green", "yellow"]), 7)))
    # ['red', 'green', 'yellow', 'red', 'green', 'yellow', 'red']
    print(list(repeat("Python", 3)))  # ['Python', 'Python', 'Python']


def chaining_and_slicing() -> None:
    """chain joins iterables; islice slices any iterator lazily."""
    print(list(chain([1, 2], (3, 4), "ab")))  # [1, 2, 3, 4, 'a', 'b']
    squares = (n * n for n in count(1))  # infinite generator
    print(list(islice(squares, 5)))  # [1, 4, 9, 16, 25]
    # takewhile stops at the first value that fails the predicate.
    print(list(takewhile(lambda n: n < 20, count(0, 7))))  # [0, 7, 14]


def running_totals_and_pairs() -> None:
    """accumulate builds running totals; pairwise gives neighbours."""
    sales = [120, 80, 200, 50]
    print(list(accumulate(sales)))  # [120, 200, 400, 450]
    print(list(accumulate(sales, max)))  # [120, 120, 200, 200]
    temperatures = [18, 21, 19, 24]
    changes = [b - a for a, b in pairwise(temperatures)]
    print(changes)  # [3, -2, 5]


def combinatorics() -> None:
    """product, permutations and combinations without nested loops."""
    sizes = ["S", "M"]
    colours = ["black", "white"]
    print(list(product(sizes, colours)))
    # [('S', 'black'), ('S', 'white'), ('M', 'black'), ('M', 'white')]
    # Podium order matters -> permutations.
    print(list(permutations(["Ana", "Ben", "Cid"], 2)))
    # [('Ana', 'Ben'), ('Ana', 'Cid'), ('Ben', 'Ana'),
    #  ('Ben', 'Cid'), ('Cid', 'Ana'), ('Cid', 'Ben')]
    # A two-person team: order does not matter -> combinations.
    print(list(combinations(["Ana", "Ben", "Cid"], 2)))
    # [('Ana', 'Ben'), ('Ana', 'Cid'), ('Ben', 'Cid')]


def grouping_sorted_data() -> None:
    """groupby needs the data sorted by the grouping key first."""
    people = [
        ("Madrid", "Ana"),
        ("Getafe", "Ben"),
        ("Madrid", "Cid"),
        ("Getafe", "Dee"),
    ]
    people.sort(key=lambda person: person[0])  # sort before grouping!
    for city, members in groupby(people, key=lambda person: person[0]):
        names = [name for _, name in members]
        print(city, names)
    # Getafe ['Ben', 'Dee']
    # Madrid ['Ana', 'Cid']


if __name__ == "__main__":
    infinite_iterators_bounded()
    chaining_and_slicing()
    running_totals_and_pairs()
    combinatorics()
    grouping_sorted_data()
