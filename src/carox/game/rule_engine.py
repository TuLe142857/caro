import enum
from dataclasses import dataclass, field

from .board import Board
from .position import Position


class GameResult(enum.StrEnum):
    X_WINS = "X_WINS"
    O_WINS = "O_WINS"
    DRAW = "DRAW"
    ONGOING = "ONGOING"


@dataclass(frozen=True, kw_only=True)
class RuleSet:
    board_size: int = field(default=15)
    win_length: int = field(default=5)
    exact_win: bool = field(default=False)
    blocked_both_ends_invalid: bool = field(default=False)

    def __post_init__(self) -> None:
        if not (isinstance(self.win_length, int) and self.win_length > 2):
            raise ValueError("win_length must be an integer greater than 2.")

        if not (isinstance(self.board_size, int) and self.board_size >= 3):
            raise ValueError("board_size must be an integer greater than or equal to 3.")

        if self.win_length > self.board_size:
            raise ValueError("win_length cannot be greater than board_size.")


class RuleEngine:
    def __init__(self, rule_set: RuleSet):
        self._rule_set = rule_set

    @property
    def rule_set(self) -> RuleSet:
        return self._rule_set

    def check_win(self, board: Board, last_move: Position | None = None) -> GameResult:  # type: ignore
        pass
