# snake.py
"""Classe Snake : logique du serpent."""

from collections import deque
import settings


class Snake:
    def __init__(self):
        # Position de départ : au centre de la grille
        start_x = settings.COLS // 2
        start_y = settings.ROWS // 2

        # Corps du serpent : deque de (col, row)
        # La tête est à l'index 0
        self.body = deque()
        for i in range(settings.INITIAL_LENGTH):
            self.body.append((start_x - i, start_y))

        self.direction = settings.RIGHT      # direction actuelle
        self.next_direction = settings.RIGHT # direction demandée (buffer)
        self.grow_pending = 0                # nombre de segments à ajouter

    # ─── Propriétés utiles ─────────────────────────────
    @property
    def head(self):
        return self.body[0]

    @property
    def length(self):
        return len(self.body)

    # ─── Contrôles ─────────────────────────────────────
    def set_direction(self, new_dir):
        """Change la direction, en interdisant le demi-tour immédiat."""
        # Un vecteur opposé = (dx, dy) * -1
        opposite = (-self.direction[0], -self.direction[1])
        if new_dir != opposite and new_dir != self.direction:
            self.next_direction = new_dir

    # ─── Mise à jour ───────────────────────────────────
    def move(self):
        """Avance d'une case dans la direction courante."""
        self.direction = self.next_direction
        hx, hy = self.head
        dx, dy = self.direction
        new_head = (hx + dx, hy + dy)

        self.body.appendleft(new_head)

        # Si on doit grandir, on ne retire pas la queue
        if self.grow_pending > 0:
            self.grow_pending -= 1
        else:
            self.body.pop()

    def grow(self, amount=1):
        """Programme la croissance du serpent."""
        self.grow_pending += amount

    # ─── Collisions ────────────────────────────────────
    def collides_with_wall(self):
        hx, hy = self.head
        return not (0 <= hx < settings.COLS and 0 <= hy < settings.ROWS)

    def collides_with_self(self):
        """La tête touche-t-elle le corps ?"""
        return self.head in list(self.body)[1:]

    def occupies(self, cell):
        """Le serpent occupe-t-il cette case ?"""
        return cell in self.body