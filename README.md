# Tiny Checkers

A checkers engine (8x8 English draughts) in at most 4,096 bytes of Python.

`main.py` is the whole engine: bitboards, alpha-beta negamax with iterative
deepening to a fixed node budget, transposition table, killer + history move
ordering, quiescence through captures, and a material + piece-square
evaluation. It plays the make.fun house ladder over HTTP, deterministically
(fixed node budget, no clock, no randomness).

Entry for "The strongest checkers engine in 4 KB of Python" (make.fun).
