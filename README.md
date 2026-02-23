# Gambling Edge Simulator

In recent years, social media has increased the visibiliy + promotion of gambling (purely anectdotal). Obviously, these meme's on Instagram or TikTok don't directly lead to gambling, however they definitely subconsously make you feel like "wow if these streamers are doign it, why can't I?"
I read in a book that the best way to break a bad habit is to pile up evidence as to why a habit is bad to the point that you never want to do it again (not saying I have a gambling addiction. just hoping to help people who do).
One app that I have used, as well as have plenty of friends that regularly use, is PrizePicks. I want to show how gambling/betting on PrizePicks and other apps will almost ALWAYS result to you losing money. I will be doing this through a Monte Carlo simulation engine that quantifies expected value (EV), variance, and bankroll risk across various gambling products.
I will start with a PrizePicks-style parlay model, then expanding to roulette and blackjack.

## Goals
- Make house edge visible with math + simulation
- Produce clear, reproducible results (seeded RNG)
- Clean architecture so new games slot in easily

## Quickstart
```bash
uv venv
source .venv/bin/activate
uv pip install -e ".[dev]"

python -m gambling_edge_sim --help
python -m gambling_edge_sim prizepicks --bankroll 500 --bet 10 --legs 4 --p 0.52 --plays 200 --runs 5000
pytest
ruff check .
ruff format .
mypy src