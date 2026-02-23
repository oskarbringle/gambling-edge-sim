from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable
import math

@dataclass(frozen=True)
class Summary:
    runs: int
    start: float
    mean_end: float
    median_end: float
    p_profit: float
    p_ruin: float

    def __str__(self) -> str:
        return (
            f"Runs: {self.runs}\n"
            f"Starting bankroll: {self.start}\n"
            f"Mean ending bankroll: {self.mean_end}\n"
            f"Median ending bankroll: {self.median_end}\n"
            f"P(profit): {self.p_profit}\n"
            f"P(ruin): {self.p_ruin}\n"
        )

def _median(sorted_vals: list[float]) -> float:
    n = len(sorted_vals)
    mid = n // 2
    if n % 2 == 1:
        return sorted_vals[mid]
    return 0.5 * (sorted_vals[mid - 1] + sorted_vals[mid])

def summarize_endings(endings: Iterable[float], starting_bankroll: float) -> Summary:
    # vals is just our ending money in a iterable float
    vals = list(endings)
    if not vals:
        raise ValueError("No endings to summarize")
    svals = sorted(vals)
    n = len(svals)
    mean_end = sum(svals) / n
    median_end = _median(svals)
    p_profit = sum(1 for x in svals if x > starting_bankroll) / n
    p_ruin = sum(1 for x in svals if x <= 0.0 ) / n

    return Summary(
        runs=n,
        start=starting_bankroll,
        mean_end=mean_end,
        median_end=median_end,
        p_profit=p_profit,
        p_ruin=p_ruin
    )
    

    
