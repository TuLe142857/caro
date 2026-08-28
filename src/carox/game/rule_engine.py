import enum
from dataclasses import dataclass, field

from .board import Board
from .mark import Mark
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

    def check_win(self, board: Board, last_move: Position | None = None) -> GameResult:
        """Return the result of the game represented by ``board``.

        When available, ``last_move`` limits the win check to the mark placed
        there. Without it, the whole board is checked, which is useful when
        validating a loaded game.
        """
        if last_move is not None:
            mark = board.get_cell(last_move)
            if mark is not None and self._is_winning_move(board, last_move, mark):
                return GameResult.X_WINS if mark == Mark.X else GameResult.O_WINS
        else:
            for position, mark in board.iter_cells():
                if mark is not None and self._is_winning_move(board, position, mark):
                    return GameResult.X_WINS if mark == Mark.X else GameResult.O_WINS

        if not any(board.iter_empty_cells()):
            return GameResult.DRAW

        return GameResult.ONGOING

    def _is_winning_move(self, board: Board, position: Position, mark: Mark) -> bool:
        directions = (Position(0, 1), Position(1, 0), Position(1, 1), Position(1, -1))
        for direction in directions:
            backward_count = self._count_marks(board, position, mark, -direction)
            forward_count = self._count_marks(board, position, mark, direction)
            line_length = 1 + backward_count + forward_count

            if self._rule_set.exact_win:
                is_valid_length = line_length == self._rule_set.win_length
            else:
                is_valid_length = line_length >= self._rule_set.win_length

            if not is_valid_length:
                continue

            if self._rule_set.blocked_both_ends_invalid:
                before_position = position - (backward_count + 1) * direction
                after_position = position + (forward_count + 1) * direction
                is_blocked_before = (
                    (0 <= before_position.row < board.size)
                    and (0 <= before_position.col < board.size)
                    and board.get_cell(before_position) is not None
                )
                is_blocked_after = (
                    (0 <= after_position.row < board.size)
                    and (0 <= after_position.col < board.size)
                    and board.get_cell(after_position) is not None
                )
                if is_blocked_before and is_blocked_after:
                    continue
            return True

        return False

    @staticmethod
    def _count_marks(board: Board, position: Position, mark: Mark, direction: Position) -> int:
        count = 0
        position += direction
        while (0 <= position.row < board.size) and (0 <= position.col < board.size):
            if board.get_cell(position) != mark:
                break
            count += 1
            position += direction
        return count
