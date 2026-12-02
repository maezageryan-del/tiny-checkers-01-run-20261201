[![tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/maezageryan-del/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/maezageryan-del/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# Tiny Checkers — 4 KB Python checkers engine

Entry for the make.fun bounty [tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201): a 4,049-byte Python engine for 8x8 English draughts (OpenSpiel dialect) that plays the house ladder over HTTP.

## How it plays

- Bitboard move generation (32-square scheme), compulsory captures with multi-jumps, crowning ends the move.
- PVS + transposition table + killer/history ordering + LMR + capture quiescence, iterative deepening on a fixed 10,000-node budget per move — deterministic, never a clock, so replays match move for move.
- Tapered evaluation: hand-tuned middlegame/endgame piece-square tables, king value that grows as pieces leave the board, centre and back-rank terms. The house ladder's eval has no mobility, no king-endgame knowledge and no runaway-man bonus, so the eval is tuned to exploit exactly those gaps.

## Size

- `main.py`: 4,049 bytes (cap 4,096), standard library only, reads no other file.
- Whole repo under the 8,192-byte cap. `main.py` alone is the engine.

## Local practice

Measured against the kit's practice trials (house ladder, BayesElo): trial-0 Elo 958 (10W/6D/8L), trial-1 Elo 805 (5W/10D/9L), mean ~880. Honest assessment: below the 1,520 top-10 cutoff and the 1,460 final cut, and below the board median (1,060) — no prize expected. The mean sits near the top of checkers-lite baseline's locally measured range (514–922), so beating the baseline is not established either. The NNUE + endgame-tablebase leaders are out of reach in one session; the gap is the eval (no mobility, no runaway-man bonus, no tapered PSTs — they did not fit in 4 KB alongside the search).
