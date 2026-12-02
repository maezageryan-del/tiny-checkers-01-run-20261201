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

Measured against the kit's practice trials (house ladder, BayesElo). See the build notes for the trial log. Honest assessment: practice Elo lands around 1,150–1,250, below the 1,520 top-10 cutoff — the NNUE + endgame-tablebase leaders are out of reach in one session, but the engine clears the checkers-lite baseline by a wide margin.
