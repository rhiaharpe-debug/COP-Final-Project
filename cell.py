
import pygame as p
class Cell:
    def __init__(self,value,row,col,screen):
        self.value=value
        self.is_given = value != 0
        self.notes = []
        self.row=row
        self.col=col
        self.screen=screen
        self.sketched_value=0
        self.selected=False

        # Added Size and Position
        self.size = 44
        self.offset_x=0
        self.offset_y=0

    def set_cell_value(self,value):
        self.value=value
        self.notes.clear()
        self.sketched_value=0

    def set_sketched_value(self,value):
        if self.is_given or self.value != 0:
            return

        if value == 0:
            self.notes.clear()
        elif value in self.notes:
            self.notes.remove(value)
        elif 1 <= value <= 9:
            self.notes.append(value)

        self.sketched_value = self.notes[-1] if self.notes else 0

    def draw(self):
        s=self.size
        x=self.offset_x + self.col*s
        y=self.offset_y + self.row*s

        black = (25, 25, 25)
        blue = (25, 85, 190)
        gray = (90, 90, 105)


        if self.value!=0:

            color = black if self.is_given else blue
            font = p.font.Font(None, int(s * 0.8))
            text = font.render(str(self.value), True, color)
            center = (x + s // 2, y + s // 2)
            self.screen.blit(text,text.get_rect(center=center))

        elif self.notes:
            font = p.font.Font(None, int(s * 0.34))

            padding = 4
            spacing = (s - 2 * padding) / 3

            for digit in self.notes:
                note_row, note_col = divmod(digit - 1, 3)

                cx = round(x + padding + (note_col + 0.5) * spacing)
                cy = round(y + padding + (note_row + 0.5) * spacing)

                active = digit == self.sketched_value
                font.set_bold(active)
                color = blue if active else gray
                text = font.render(str(digit), True, color)
                self.screen.blit(text,text.get_rect(center=(cx, cy)))

        if self.selected:
            p.draw.rect(
                self.screen,
                (255,0,0),
                (x,y,s,s),
                3
            )
