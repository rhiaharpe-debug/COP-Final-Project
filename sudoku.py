"""Sudoku game entry point. The TODOs in the three screen functions are for the team to complete."""

import pygame as p

from board import Board


# These dimensions are examples. Board currently draws the top edge of the grid at y = 165.
WINDOW_SIZE = (600, 750)
BOARD_SIZE = 450

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

def draw_text(message, text_font, color, x, y):
    screen = p.display.get_surface()
    text = text_font.render(message, True, color)
    screen.blit(text, text.get_rect(center=(x,y)))

def draw_button(label, rectangle):
    screen = p.display.get_surface()
    p.draw.rect(screen, (225, 235, 250), rectangle, border_radius=8)
    p.draw.rect(screen, BLACK, rectangle, width=2, border_radius=8)
    draw_text(label, button_font, BLACK, *rectangle.center)

def choose_difficulty(screen):
    """Show the start screen and return "easy", "medium", or "hard". Return None if the window closes."""
    buttons = [
        ("Easy", p.Rect(80, 350, 130, 60)),
        ("Medium", p.Rect(235, 350, 130, 60)),
        ("Hard", p.Rect(390, 350, 130, 60))
    ]
    while True:
        screen.fill(WHITE)
        draw_text("Sudoku", font, BLACK, 300, 180)
        draw_text("Choose a Difficulty", button_font, BLACK, 300, 280)

        for label, rectangle in buttons:
            draw_button(label, rectangle)

        p.display.flip()

        for event in p.event.get():
            if event.type == p.QUIT:
                return None

            if event.type == p.MOUSEBUTTONDOWN:
                for label, rectangle in buttons:
                    if rectangle.collidepoint(event.pos):
                        return label.lower()

        clock.tick(60)

def find_conflicts(board):
    grid = board.board
    conflicts = []

    for row in range(9):
        for col in range(9):
            value = grid[row][col]

            if value == 0 or board.original_board[row][col] != 0:
                continue

            column = [grid[r][col] for r in range(9)]

            top = (row // 3) * 3
            left = (col // 3) * 3
            box = [
                grid[r][c]
                for r in range(top, top + 3)
                for c in range(left, left + 3)
            ]

            if (grid[row].count(value) > 1
                    or column.count(value) > 1
                    or box.count(value) > 1):
                conflicts.append((row, col))

    return conflicts

def play_game(screen, board):
    buttons = [
        ("Reset", p.Rect(60, 620, 130, 50)),
        ("Restart", p.Rect(235, 620, 130, 50)),
        ("Exit", p.Rect(410, 620, 130, 50))
    ]

    row, col = 0, 0
    board.select(row, col)
    reviewing = False

    while True:
        screen.fill(WHITE)

        board.draw()

        if reviewing:
            conflicts = find_conflicts(board)
            orange = (195, 75, 10)
            size = board.cell_size

            for r, c in conflicts:
                x = board.x + (c + 1) * size - 10
                y = board.y + r * size + 10
                p.draw.circle(screen, orange, (x, y), 4)

            if conflicts:
                message = f"Orange dots mark conflicting entries ({len(conflicts)})"
            else:
                message = " No conflicts so far. Fill the remaining blanks."

            draw_text(message, small_font, orange,
                      screen.get_width() // 2, board.y - 105)

        for label, rectangle in buttons:
            draw_button(label, rectangle)

        center_x = screen.get_width() // 2

        draw_text("1-9 to add or remove a note", small_font, BLACK,
                  center_x, board.y - 65)
        draw_text("Enter confirms the blue note  |  Delete clears the cell", small_font,
                  BLACK, center_x, board.y - 35)

        p.display.flip()

        for event in p.event.get():

            if event.type == p.QUIT:
                return None

            if event.type == p.MOUSEBUTTONDOWN:

                clicked_cell = board.click(*event.pos)

                if clicked_cell is not None:
                    row, col = clicked_cell
                    board.select(row, col)

                for label, rectangle in buttons:
                    if rectangle.collidepoint(event.pos):

                        if label == "Reset":
                            board.reset_to_original()
                            board.select(0,0)
                            reviewing = False

                        elif label == "Restart":
                            return "restart"

                        elif label == "Exit":
                            return None

            if event.type == p.KEYDOWN:

                if board.selected is not None:
                    row, col = board.selected

                    cell = board.cells[row][col]

                    if event.unicode in tuple("123456789") and cell.value == 0:
                        board.sketch(int(event.unicode))
                    elif event.key in (p.K_RETURN, p.K_KP_ENTER):
                        if cell.sketched_value != 0:
                            board.place_number(cell.sketched_value)

                            if board.is_full():
                                if board.check_board():
                                    return "win"
                                if not reviewing:
                                    action = show_result(screen, "lose")

                                    if action != "review":
                                        return action

                                reviewing = True

                                conflicts = find_conflicts(board)
                                if conflicts:
                                    board.select(*conflicts[0])

                    elif event.key in (p.K_BACKSPACE, p.K_DELETE):
                        board.clear()

                    elif event.key == p.K_UP and row > 0:
                        row -= 1
                        board.select(row, col)

                    elif event.key == p.K_DOWN and row < 8:
                        row += 1
                        board.select(row, col)

                    elif event.key == p.K_LEFT and col > 0:
                        col -= 1
                        board.select(row, col)

                    elif event.key == p.K_RIGHT and col < 8:
                        col += 1
                        board.select(row, col)

        clock.tick(60)
    """Run one game. Return "win" or "lose" when the board is full, "restart" on Restart, or None on exit."""




def show_result(screen, result):
    if result == "win":
        message = "Congratulations! You Won!"

    else:
        message = "Game Over! Incorrect Board"

    if result == "lose":
        buttons = [
            ("Review",p.Rect(65, 420, 130, 60)),
            ("Restart",p.Rect(235, 420, 130, 60)),
            ("Exit",p.Rect(405, 420, 130, 60))
        ]
    else:
        buttons = [
            ("Restart", p.Rect(150, 420, 130, 60)),
            ("Exit",p.Rect(320, 420, 130, 60))
        ]
    while True:
        screen.fill(WHITE)

        draw_text(message, button_font, BLACK, 300, 280)
        draw_text("What would you like to do?", small_font, BLACK, 300, 350)

        for label, rectangle in buttons:
            draw_button(label, rectangle)

        p.display.flip()

        for event in p.event.get():

            if event.type == p.QUIT:
                return None

            if event.type == p.MOUSEBUTTONDOWN:
                for label, rectangle in buttons:
                    if rectangle.collidepoint(event.pos):
                        if label == "Exit":
                            return None
                    return label.lower()

        clock.tick(60)

    """Show the win or loss screen. Return "restart" if the player chooses to play again, or None on exit."""
    # TODO: Draw the screen for "win" or "lose", then wait for a button click or the window to close.
    


def main():
    """Set up the window, let the player choose a difficulty, run the game, and show the result when the board is full."""
    p.init()

    global font, button_font, small_font, clock
    font = p.font.Font(None, 72)
    button_font = p.font.Font(None, 32)
    small_font = p.font.Font(None, 24)
    clock = p.time.Clock()

    screen = p.display.set_mode(WINDOW_SIZE)
    p.display.set_caption("Sudoku")

    while True:
        difficulty = choose_difficulty(screen)
        if difficulty is None:
            break

        board = Board(BOARD_SIZE, BOARD_SIZE, screen, difficulty)
        result = play_game(screen, board)
        if result is None:
            break
        if result == "restart":
            continue

        if show_result(screen, result) != "restart":
            break

    p.quit()



if __name__ == "__main__":
    main()



