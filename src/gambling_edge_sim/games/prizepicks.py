from __future__ import annotations

import random
from dataclasses import dataclass

from gambling_edge_sim.core.rng import RNG

DEFAULT_MULTIPLIERS: dict[int, float] = {
    2: 3.0,
    3: 5.0,
    4: 10.0,
    5: 20.0,
    6: 40.0,
}


@dataclass(frozen=True)
class PrizePicksConfig:
    starting_bankroll: float
    bet_size: float
    legs: int
    p: float
    plays: int
    runs: int
    seed: int = 12345
    multiplier_override: float | None = None


def payout_multiplier(legs: int, multiplier_override: float | None) -> float:
    if multiplier_override is not None:
        if multiplier_override <= 0.0:
            raise ValueError("Multiplier override must be greater than 0")
        return multiplier_override
    if legs not in DEFAULT_MULTIPLIERS:
        raise ValueError(f"No default multiplier for {legs} legs")
    return DEFAULT_MULTIPLIERS[legs]


def expected_value_per_bet(bet: float, legs: int, p: float, mult: float | None) -> float:
    win_prob = p**legs
    mult = payout_multiplier(legs, mult)
    profit_if_win = bet * (mult - 1.0)
    loss_if_lose = -bet
    return win_prob * profit_if_win + (1.0 - win_prob) * loss_if_lose


def win_probability_per_bet(legs: int, p: float) -> float:
    return p**legs


def simulate_one_bet(rng: random.Random, bet: float, legs: int, p: float, mult: float) -> float:
    win_all = True
    for _ in range(legs):
        if rng.random() >= p:
            win_all = False
            break
    if win_all:
        return bet * (mult - 1.0)
    return -bet


def simulate_one_session(cfg: PrizePicksConfig, rng: random.Random) -> float:
    mult = payout_multiplier(cfg.legs, cfg.multiplier_override)
    bankroll = cfg.starting_bankroll
    for _ in range(cfg.plays):
        if bankroll < cfg.bet_size:
            return bankroll
        bankroll += simulate_one_bet(rng, cfg.bet_size, cfg.legs, cfg.p, mult)

    return bankroll


def simulate_prizepicks_runs(cfg: PrizePicksConfig) -> list[float]:
    if cfg.starting_bankroll <= 0.0:
        raise ValueError("Starting bankroll must be greater than 0")
    if cfg.bet_size <= 0.0:
        raise ValueError("Bet size must be greater than 0")
    if cfg.legs <= 1:
        raise ValueError("Must have at least 2 legs")
    if cfg.plays < 1 or cfg.runs < 1:
        raise ValueError("Must have at least 1 play and 1 run")
    if not (0.0 < cfg.p < 1.0):
        raise ValueError("Win probability p must be between 0 and 1")

    rng = RNG(cfg.seed).create()
    endings: list[float] = []
    for _ in range(cfg.runs):
        sub_seed = rng.randint(0, 2**32 - 1)
        run_rng = random.Random(sub_seed)
        endings.append(simulate_one_session(cfg, run_rng))
    return endings
