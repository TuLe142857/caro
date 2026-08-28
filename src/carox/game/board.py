from __future__ import annotations

from collections.abc import Iterator

from .exception import InvalidMoveError
from .mark import Mark
from .position import Position


class Board:
    def __init__(self, size: int, init_value: list[list[Mark | None]] | None = None):
        if not (isinstance(size, int) and size > 2):
            raise ValueError("Board size must be integer greater than 2.")

        self._size = size
        if init_value is not None:
            self._cells = [[init_value[row][col] for col in range(size)] for row in range(size)]
        else:
            self._cells = [[None] * self._size for _ in range(self._size)]

    @property
    def size(self) -> int:
        return self._size

    def get_cell(self, position: Position) -> Mark | None:
        """

        Args:
            position: Position to get mark. Not support negative value.

        Raises:
            IndexError: Position outside board
        """
        if not ((0 <= position.row < self._size) and (0 <= position.col < self._size)):
            raise IndexError("Position outside board")
        return self._cells[position.row][position.col]

    def place(self, position: Position, mark: Mark) -> None:
        """

        Args:
            position: Position to place mark. Not support negative value.
            mark:

        Raises:
            IndexError: Position outside of board
            InvalidMoveError: Cell is not empty
        """
        if self.get_cell(position) is not None:
            raise InvalidMoveError("Cell is not empty.")

        self._cells[position.row][position.col] = mark

    def iter_cells(self) -> Iterator[tuple[Position, Mark | None]]:
        for r in range(self.size):
            for c in range(self.size):
                yield Position(r, c), self._cells[r][c]

    def iter_empty_cells(self) -> Iterator[Position]:
        for position, mark in self.iter_cells():
            if mark is None:
                yield position

    def copy(self) -> Board:
        return Board(self._size, self._cells)
