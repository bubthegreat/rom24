"""The human race: its rules for the core pack."""

from __future__ import annotations

from typing import override

from rom24 import api


@api.race("human")
class Human(api.PcRace):
    """Stock handler.c get_curr_stat 743-744 and get_max_train 764-768: a
    human goes one higher than the table says, in training only with the
    class's prime attribute."""

    @override
    def stat_cap(self, stat: int, prime: bool) -> int:
        return super().stat_cap(stat, prime) + 1

    @override
    def train_cap(self, stat: int, prime: bool) -> int:
        return super().train_cap(stat, prime) + (1 if prime else 0)
