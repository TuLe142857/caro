from __future__ import annotations

from dataclasses import asdict
from typing import Any, Self

from .board import Board
from .exception import GameError, GameFinishedError, InvalidMoveError
from .mark import Mark
from .position import Position
from .rule_engine import GameResult, RuleEngine, RuleSet


class Game:
    def __init__(self, rule_set: RuleSet, first_turn: Mark):
        self._rule_engine = RuleEngine(rule_set)
        self._board = Board(rule_set.board_size)
        self._move_history: list[Position] = []
        self._first_turn = first_turn
        self._current_turn = first_turn
        self._result: GameResult = GameResult.ONGOING

    @property
    def rule_engine(self) -> RuleEngine:
        return self._rule_engine

    @property
    def board(self) -> Board:
        return self._board

    @property
    def first_turn(self) -> Mark:
        return self._first_turn

    @property
    def current_turn(self) -> Mark:
        return self._current_turn

    @property
    def move_history(self) -> tuple[Position, ...]:
        return tuple(self._move_history)

    @property
    def last_move(self) -> Position | None:
        return self._move_history[-1] if len(self._move_history) > 0 else None

    @property
    def result(self) -> GameResult:
        return self._result

    def make_move(self, position: Position) -> GameResult:
        if self._result != GameResult.ONGOING:
            raise GameFinishedError("Game already finished")

        self._board.place(position, self.current_turn)
        self._move_history.append(position)
        self._current_turn = Mark.X if self._current_turn == Mark.O else Mark.O

        self._result = self._rule_engine.check_win(self._board, position)
        return self._result

    def to_dict(self) -> dict[str, Any]:
        return {
            "rule_set": asdict(self._rule_engine.rule_set),
            "first_turn": self._first_turn.value,
            "moves": [asdict(position) for position in self._move_history],
            "result": self._result.value,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self:
        """
        Raises:
            GameFinishedError:
        """
        required_fields = {
            "rule_set": dict,
            "first_turn": str,
            "moves": list,
            "result": str,
        }
        for k, t in required_fields.items():
            if k not in data:
                raise ValueError(f"Missing required field {k}")
            if not isinstance(data[k], t):
                raise ValueError(f"Invalid type for key {k}. Expect type {t}, got {type(data[k])}")
        try:
            rule_set = RuleSet(**data["rule_set"])
            first_turn = Mark(data["first_turn"])
            moves = data["moves"]
            result = data["result"]
            game = cls(rule_set=rule_set, first_turn=first_turn)
            for m in moves:
                pos = Position(**m)
                game.make_move(pos)
            if game.result != result:
                raise GameError("Invalid game result.")
            return game
        except (TypeError, ValueError, IndexError, InvalidMoveError) as e:
            raise GameError("Invalid game data") from e
