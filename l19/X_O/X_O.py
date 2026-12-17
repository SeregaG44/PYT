def getBoard(Board) -> list[list[str]]:
    Board = [
        ["_", "_", "_"],
        ["_", "_", "_"],
        ["_", "_", "_"],
    ]
    return Board


def updateBoard(Board):
    while True:
        movePrompt = input("Де ставили (хрестик або нулик (0-8)): ")
        if movePrompt == "x" or movePrompt == "o":
            print("Поле зайняте")
