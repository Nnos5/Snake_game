# snake.py
"""Classe Snake : logique du serpent."""

from collections import deque
import settings


class Snake:
    def __init__(self, start_col=None, start_row=None,
                 head_color=None, body_color=None):
        if start_col is None:
            start_col = settings.COLS // 2
        if start_row is None:
            start_row = settings.ROWS // 2

        self.body = deque()
        for i in range(settings.INITIAL_LENGTH):
            self.body.append((start_col - i, start_row))

        self.direction = settings.RIGHT
        self.next_direction = settings.RIGHT
        self.grow_pending = 0

        self.head_color = head_color or settings.SNAKE_HEAD
        self.body_color = body_color or settings.SNAKE_BODY

    @property
    def head(self):
        return self.body[0]

    @property
    def length(self):
        return len(self.body)

    def set_direction(self, new_dir):
        opposite = (-self.direction[0], -self.direction[1])
        if new_dir != opposite and new_dir != self.direction:
            self.next_direction = new_dir

    def move(self):
        self.direction = self.next_direction
        hx, hy = self.head
        dx, dy = self.direction
        new_head = (hx + dx, hy + dy)
        self.body.appendleft(new_head)
        if self.grow_pending > 0:
            self.grow_pending -= 1
        else:
            self.body.pop()

    def grow(self, amount=1):
        self.grow_pending += amount

    def collides_with_wall(self):
        hx, hy = self.head
        return not (0 <= hx < settings.COLS and 0 <= hy < settings.ROWS)

    def collides_with_self(self):
        return self.head in list(self.body)[1:]

    def occupies(self, cell):
        return cell in self.body