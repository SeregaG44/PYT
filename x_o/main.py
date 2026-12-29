from src.config import BOARD_SIZE, EMPTY_CELL, PLAYER_O, PLAYER_X
from src.utils import get_board, print_board

"""імпорт контстант та функій з папки src """

VALID_SYMBOLS = {PLAYER_X, PLAYER_O}
"""Проверка ввода: в update_board строка if symbol not in
 VALID_SYMBOLS: проверяет, что игрок ввёл разрешённый символ,
  а не что-то постороннее  (например, "_" или "z")."""


def update_board(board: list[list[str]]):
    """Запрашивает координаты и символ у игрока и записывает ход на доску.
    Повторяет запрос, пока пользователь не укажет допустимый символ
    (``PLAYER_X`` или ``PLAYER_O``) и свободную клетку со значением
    ``EMPTY_CELL``. После записи выводит обновлённое поле через
    ``print_board`"""

    print("Де ставити?")
    while True:
        row = int(input("Введіть індекс рядка (0-2): "))
        col = int(input("Введіть індекс стовпчика (0-2): "))
        symbol = input(f"Введіть символ ({PLAYER_X} або {PLAYER_O}): ")

        if symbol not in VALID_SYMBOLS:
            print(f"Некоректний символ. Використовуйте {PLAYER_X} або {PLAYER_O}")
            continue

        if board[row][col] == EMPTY_CELL:
            board[row][col] = symbol
            print_board(board)
            return

        print("Клітинка вже зайнята")


def get_x_o_and(board: list[list[str]]) -> bool:
    return all(EMPTY_CELL not in row for row in board)


"""Проверяет, не осталось ли на доске пустых клеток (условие ничьей)."""


def get_x_o_win(board: list[list[str]]) -> str:
    """Проверяет строки, столбцы и диагонали на наличие победителя.

    Возвращает символ победителя или ``""``, если победной линии ещё нет.
    """

    for row in range(BOARD_SIZE):
        if board[row][0] == board[row][1] == board[row][2] != EMPTY_CELL:
            return board[row][0]

    for col in range(BOARD_SIZE):
        if board[0][col] == board[1][col] == board[2][col] != EMPTY_CELL:
            return board[0][col]

    if board[0][0] == board[1][1] == board[2][2] != EMPTY_CELL:
        return board[0][0]

    if board[0][2] == board[1][1] == board[2][0] != EMPTY_CELL:
        return board[0][2]

    return ""


def main() -> None:
    """Запускает главный цикл консольної гри до перемоги або нічиєї."""
    board = get_board()
    while True:
        update_board(board)
        winner = get_x_o_win(board)
        if winner:
            print(f"Переміг {winner}")
            break

        if get_x_o_and(board):
            print("Нічия!")
            break


main()
