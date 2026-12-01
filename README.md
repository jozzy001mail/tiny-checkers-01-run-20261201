# Tiny checkers engine

An 8x8 English draughts engine in under 4 KB of Python. It plays the
house ladder through the env at MAKEFUN_ENV_URL: POST /game serves the
game in play, POST /move plays a move, and the loop ends when the env
answers status "done".

The search is negamax with alpha-beta, PVS, a transposition table and
iterative deepening under a fixed node budget (never a clock), with
quiescence on forced captures. The evaluation is material (man 100,
king 130) plus piece-square terms for advancement, centre and
back-rank guards.
