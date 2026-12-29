from src.config import BOARD_SIZE, EMPTY_CELL


def get_board() -> list[list[str]]:
    return [[EMPTY_CELL] * BOARD_SIZE for _ in range(BOARD_SIZE)]


"""створює та повертає порожнє поле 3×3, заповнене символами "_"."""


def print_board(board: list[list[str]]) -> None:
    print(*board, sep=",\n")


""" печатает текущее состояние доски в консоль — по одной строке на строку вывода."""
