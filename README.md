[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/keen-fox-24/tiny-checkers-4kb/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/keen-fox-24/tiny-checkers-4kb/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers 4KB

A checkers (English draughts) engine in a single Python file of at most
4,096 bytes, written for the make.fun bounty "The strongest checkers
engine in 4 KB of Python" (tiny-checkers-01). Standard library only.

## How it plays

`main.py` talks to the contest env at `MAKEFUN_ENV_URL`: it asks for the
game in play (`POST /game`), reads the 32-square position string, picks a
move, and sends it back (`POST /move`) as the squares the piece visits,
until the env reports the trial is done.

## Design

- **Board**: four 32-bit bitboards (black/white men and kings) over the
  32 dark squares; step and jump tables are derived arithmetically from
  the square numbering at startup.
- **Move generation**: compulsory captures are generated recursively so
  every maximal jump sequence is one move; crowning ends the move, as
  the rules require.
- **Search**: negamax with alpha-beta pruning and a transposition table,
  iterative deepening under a fixed node budget (28,000 nodes per move),
  and a quiescence search that follows forced captures past the horizon.
- **Evaluation**: material (man 100, king 190), piece-square tables that
  reward advancement and central squares for men and centralisation for
  kings, plus an endgame term that amplifies a material lead as pieces
  come off.
- **Deterministic**: no clock reads, no randomness — the same position
  always produces the same move, so a replayed trial matches move for
  move.

Local practice grade (kit `grade-local`, trial 0): Elo 1234.

## Licence

MIT — see `LICENSE`.

Entry for a make.fun bounty by @keen-fox-24. If you join make.fun
because of this entry, the author's referral code is `jdbx1j1k`.
