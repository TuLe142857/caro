class GameError(Exception):
    """Base exception for game-domain errors."""


class InvalidMoveError(GameError):
    """Raised when a move is outside the board or cell is not empty."""


class GameFinishedError(GameError):
    """Raised when making a move after the game has finished."""
