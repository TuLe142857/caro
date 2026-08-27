from abc import ABC, abstractmethod
from dataclasses import dataclass

from carox.game import Board, Mark, Position, RuleEngine


@dataclass(frozen=True, kw_only=True)
class Evaluation:
    x: float
    o: float


class CaroAI(ABC):
    def __init__(self, rule_engine: RuleEngine):
        self.rule_engine = rule_engine

    @abstractmethod
    def decide_move(self, board: Board, current_turn: Mark) -> Position:
        """Return a legal empty-cell move for ``current_turn``.

        Raises:
            GameFinishedError:
        """

    @abstractmethod
    def evaluate(self, board: Board) -> Evaluation:
        """Evaluate the board using this AI's own score scale."""
