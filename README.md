# Gambling Edge Simulator

In recent years, social media has increased the visibiliy + promotion of gambling. Streamers, influencers, and viral clips of big wins create the impression that winning is common, even though they rarely show the long-term losses behind the scenes. While this visibility doesn't directly cause gambling, it can subtly normalize it and make it feel less risky than it really is.

I’ve personally used PrizePicks and have many friends who use it regularly. This project started from a simple question: what actually happens to your money if you keep playing over time?

My goal of this project is to answer this question with code, math, and simulation.

This repository implements a Monte Carlo simulation engine that models gambling behavior and quantifies:
- Expected value (EV)
- Variance and outcome distributions
- Bankroll growth or ruin probability over time

By simulating thousands of realistic betting sessions, this project makes the house edge visible and measurable. Instead of relying on anecdotes or intuition, it shows exactly how bankrolls evolve under different strategies and conditions.

The project begins with a PrizePicks-style parlay model and is designed to expand to other gambling systems such as roulette and blackjack.

## Goals
- Make house edge visible with math + simulation
- Produce clear, reproducible results (seeded RNG)
- Provide educational tool that demonstrats the long-term effects of gambling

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