import argparse
from dataclasses import dataclass

from gambling_edge_sim.games.prizepicks import (
    PrizePicksConfig,
    simulate_prizepicks_runs,
    payout_multiplier,
    expected_value_per_bet,
    win_probability_per_bet,
)
from gambling_edge_sim.core.stats import summarize_endings

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="gambling_edge-sim")
    sub = p.add_subparsers(dest="command", required=True)

    pp = sub.add_parser("prizepicks", help="Simulate a PrizePicks style power parlay.")
    bj = sub.add_parser("blackjack", help="Simulate a blackjack strategy")
    rl = sub.add_parser("roulette", help="Simulate a roulette strategy")

    pp.add_argument("--bankroll", type=float, required=True)
    pp.add_argument("--bet", type=float, required=True)
    pp.add_argument("--legs", type=int, required=True)
    pp.add_argument("--p", type=float, required=True, help="Per-leg win probability (0-1).")
    pp.add_argument("--plays", type=int, required=True)
    pp.add_argument("--runs", type=int, required=True)
    pp.add_argument("--seed", type=int, default=12345)
    pp.add_argument("--multiplier", type=float, default=None,
                    help="Override payout multiplier")

    return p

def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "prizepicks":
        cfg = PrizePicksConfig(
            starting_bankroll = args.bankroll,
            bet_size = args.bet,
            legs = args.legs,
            p = args.p,
            plays = args.plays,
            runs = args.runs,
            seed = args.seed,
            multiplier_override = args.multiplier
        )
        endings = simulate_prizepicks_runs(cfg)
        mult = payout_multiplier(cfg.legs, cfg.multiplier_override)
        win_prob = win_probability_per_bet(cfg.legs, cfg.p)
        ev = expected_value_per_bet(cfg.bet_size, cfg.legs, cfg.p,mult)
        summary = summarize_endings(
            endings, 
            starting_bankroll = cfg.starting_bankroll, 
            win_prob_per_bet=win_prob, 
            ev_per_bet=ev,
        )
        print(summary)
        return 0
    
    parser.error("Unknown command")
    return 2