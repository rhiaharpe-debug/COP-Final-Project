from board import Board

def test_click(board):
    x = board.x
    y = board.y
    size = board.cell_size
    width = board.width
    height = board.height

    assert board.click(x, y) == (0, 0)
    assert board.click(x + size, y) == (0, 1)
    assert board.click(x, y + size) == (1, 0)
    assert board.click(x + 4 * size, y + 4 * size) == (4, 4)
    assert board.click(x + 8 * size, y + 8 * size) == (8, 8)

    assert board.click(x + size - 1, y) == (0, 0)
    assert board.click(x + width - 1, y + height - 1) == (8, 8)

    assert board.click(x - 1, y) is None
    assert board.click(x, y - 1) is None
    assert board.click(x + width, y) is None
    assert board.click(x, y + height) is None

    print("All click() tests passed!")

if __name__ == "__main__":
    import pygame

    pygame.init()

    screen = pygame.display.set_mode((540, 600))
    board = Board(540, 540, screen, "easy")

    test_click(board)

    pygame.quit()