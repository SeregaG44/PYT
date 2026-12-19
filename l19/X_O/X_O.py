def get_board() -> list[list[str]]:
    board = [
        ["_", "_", "_"],
        ["_", "_", "_"],
        ["_", "_", "_"],
    ]

    return board


def update_board(board: list[list[str]]):
    print("Де ставити?")
    while True:
        row = int(input("Введіть індекс рядка (0-2): "))
        col = int(input("Введіть індекс стовпчика (0-2): "))
        symbol = input("Введіть символ (х або o): ")

        if board[row][col] == "_":
            board[row][col] = symbol
            print(*board, sep=",\n")
            return

        else:
            print("Клітинка вже зайнята")
            continue


def get_x_o_and(board: list[list[str]]) -> bool:
    return all("_" not in row for row in board)


def get_x_o_win(board: list[list[str]]) -> str:
    for row in range(3):
        if board[row][0] == board[row][1] == board[row][2] != "_":
            return board[row][0]

    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] != "_":
            return board[0][col]

    if board[0][0] == board[1][1] == board[2][2] != "_":
        return board[0][0]

    if board[0][2] == board[1][1] == board[2][0] != "_":
        return board[0][2]

    return ""


def main() -> None:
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
