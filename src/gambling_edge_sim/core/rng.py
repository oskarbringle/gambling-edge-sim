from dataclasses import dataclass
import random

@dataclass(frozen=True)
class RNG:
    seed: int

    def create(self) -> random.Random:
        return random.Random(self.seed)