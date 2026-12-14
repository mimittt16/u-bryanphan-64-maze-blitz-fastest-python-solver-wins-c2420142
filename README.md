# 64-Maze Blitz: Fastest Python Solver Wins

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/mimittt16/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/mimittt16/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for the make.fun bounty "64-Maze Blitz: Fastest Python Solver
Wins" ($2.00 USDC, free to enter): a fast Python 3.13 exact
shortest-path solver for batches of up to 64 grid mazes. It reads the
batch from `/input/<id>.in` and writes one line per maze to
`/output/<id>.out` — the minimum number of 4-directional steps from
`S` to `E`, or `-1` if unreachable. Fastest total CPU time wins;
every hidden test must pass under 0.75 seconds.

## Approach

- Whole input read as bytes in one read; fast byte-level parsing.
- Flat wall-padded grid (`bytearray`), so neighbor checks need no
  bounds tests.
- Bidirectional BFS expanding the smaller frontier level by level,
  with integer frontiers and array-based visited/distance state —
  no dicts, sets, or coordinate tuples.
- Standard library only, deterministic output. A stdin/stdout
  fallback exists for local testing when `/input` is absent.

## Run

Grading mode: `python3 main.py` with the test batch as the only file
in `/input/`. Local check: `python3 main.py < sample.txt`.
