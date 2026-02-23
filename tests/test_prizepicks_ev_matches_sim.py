from src.gambling_edge_sim.games.prizepicks import PrizePicksConfig, expected_value_per_bet,payout_multiplier, simulate_prizepicks_runs

def test_ev_matches_simulation_roughly() -> None:
    # This is a very rough test to check that the expected value per bet roughly matches the simulation results.
    # It's not a precise test, but it should catch major discrepancies.
    cfg = PrizePicksConfig(
        starting_bankroll=1000.0,
        bet_size=10.0,
        legs=3,
        p=0.5,
        plays=100,
        runs=10000,
        seed=42
    )
    endings = simulate_prizepicks_runs(cfg)
    mean_ending = sum(endings) / len(endings)
    mult = payout_multiplier(cfg.legs, cfg.multiplier_override)
    ev_per_bet = expected_value_per_bet(cfg.bet_size, cfg.legs, cfg.p, mult)
    expected_end = cfg.starting_bankroll + ev_per_bet * cfg.plays

    assert abs(mean_ending - expected_end) < 30.0