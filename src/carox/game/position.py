from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Position:
    row: int
    col: int

    def __post_init__(self) -> None:
        if not (isinstance(self.row, int) and isinstance(self.col, int)):
            raise TypeError("Row and column must be integers.")

    def __add__(self, other: Position) -> Position:
        return Position(self.row + other.row, self.col + other.col)

    def __sub__(self, other: Position) -> Position:
        return Position(self.row - other.row, self.col - other.col)

    def __neg__(self) -> Position:
        return Position(-self.row, -self.col)

    def __pos__(self) -> Position:
        return self

    def __mul__(self, other: int) -> Position:
        return Position(self.row * other, self.col * other)

    def __rmul__(self, other: int) -> Position:
        return self.__mul__(other)
