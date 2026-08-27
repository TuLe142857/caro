from dataclasses import dataclass


@dataclass(frozen=True)
class Position:
    row: int
    col: int

    def __post_init__(self) -> None:
        if not (isinstance(self.row, int) and isinstance(self.col, int)):
            raise TypeError("Row and column must be integers.")
        if self.row < 0 or self.col < 0:
            raise ValueError("Row and column must be non-negative integers.")
