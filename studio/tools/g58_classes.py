"""Print the column classes of Gerstner's grid for the brand book v4.

58 units between the margins, 2-unit gutter. Unit u starts on grid line u + 1 (line 1 is the left margin).
  .c{n}-{i}      column i of n            (n = 1..6)
  .c{n}-{i}-{j}  columns i to j of n

Usage: python3 studio/tools/g58_classes.py
"""

WIDTHS = {1: 58, 2: 28, 3: 18, 4: 13, 5: 10, 6: 8}


def start(n, i):
    return 1 + (i - 1) * (WIDTHS[n] + 2)


def end(n, j):
    return start(n, j) + WIDTHS[n] - 1


rules = []
for n, w in WIDTHS.items():
    for i in range(1, n + 1):
        for j in range(i, n + 1):
            name = f"c{n}-{i}" if i == j else f"c{n}-{i}-{j}"
            rules.append(f".{name} {{ grid-column: {start(n, i) + 1} / {end(n, j) + 2}; }}")
print("\n".join(rules))
