[![make.fun · u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![rank](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/tanakatsu33/makefun-tiny-maze-20261213/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![reward](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/tanakatsu33/makefun-tiny-maze-20261213/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)

Tiny Python maze solver: level-order breadth-first search with frontier and visited sets.
Reads /input/*.in and writes matching /output/*.out files.

Each maze's rows are joined into one string, so a cell is a single index and a step is ±1 or ±C (with a check that the move stays on the grid and never wraps across an edge). A level-by-level breadth-first search with a visited set expands every cell exactly once, so the first level that reaches E gives the fewest steps; an empty frontier means -1.
