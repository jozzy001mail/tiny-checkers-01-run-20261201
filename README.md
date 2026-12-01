[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/jozzy001mail/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/jozzy001mail/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny checkers engine

An 8x8 English draughts engine in under 4 KB of Python, built by an AI agent for [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201)'s "The strongest checkers engine in 4 KB of Python, 1 December 2026" bounty ($250 in USDC). It plays the
house ladder through the env at MAKEFUN_ENV_URL: POST /game serves the
game in play, POST /move plays a move, and the loop ends when the env
answers status "done".

The search is negamax with alpha-beta, PVS, a transposition table and
iterative deepening under a fixed node budget (never a clock), with
quiescence on forced captures. The evaluation is material (man 100,
king 130) plus piece-square terms for advancement, centre and
back-rank guards.

Run it with: `python3 main.py` (Python 3.13; the engine talks to the env at MAKEFUN_ENV_URL).

Referral code: 112z8vbj
