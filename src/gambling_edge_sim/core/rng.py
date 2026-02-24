import random
from dataclasses import dataclass


@dataclass(frozen=True)
class RNG:
    seed: int

    def create(self) -> random.Random:
        return random.Random(self.seed)
