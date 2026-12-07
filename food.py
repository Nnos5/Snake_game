# food.py
"""Classe Food : la pomme à manger."""

import random
import pygame
import settings


class Food:
    def __init__(self):
        self.cell = (0, 0)       # position en coordonnées de grille
        self.pulse = 0.0         # phase d'animation pour le "pou pulse"
        self.spawn()

    # ─── Apparition ────────────────────────────────────
    def spawn(self, snake=None):
        """Place la pomme sur une case libre (hors serpent)."""
        while True:
            col = random.randint(0, settings.COLS - 1)
            row = random.randint(0, settings.ROWS - 1)
            cell = (col, row)
            if snake is None or not snake.occupies(cell):
                self.cell = cell
                return

    # ─── Animation ─────────────────────────────────────
    def update(self, dt):
        """Fait avancer la phase de pulsation."""
        self.pulse += dt * 4.0
        # On garde pulse dans [0, 2π] pour éviter les dérives
        self.pulse %= 6.28318

    # ─── Dessin ────────────────────────────────────────
    def draw(self, surface):
        import math
        cx = self.cell[0] * settings.GRID_SIZE + settings.GRID_SIZE // 2
        cy = self.cell[1] * settings.GRID_SIZE + settings.GRID_SIZE // 2

        # Rayon qui pulse entre ~40% et ~55% de la cellule
        base = settings.GRID_SIZE * 0.40
        wave = math.sin(self.pulse) * (settings.GRID_SIZE * 0.08)
        radius = int(base + wave)

        # Halo (surface avec alpha)
        glow_size = radius * 3
        glow_surf = pygame.Surface((glow_size, glow_size), pygame.SRCALPHA)
        pygame.draw.circle(
            glow_surf,
            settings.FOOD_GLOW,
            (glow_size // 2, glow_size // 2),
            radius * 2
        )
        surface.blit(glow_surf, (cx - glow_size // 2, cy - glow_size // 2))

        # Pomme principale
        pygame.draw.circle(surface, settings.FOOD_COLOR, (cx, cy), radius)

        # Petit reflet (effet brillant en haut à gauche)
        highlight = (cx - radius // 3, cy - radius // 3)
        pygame.draw.circle(surface, (255, 200, 210), highlight, max(2, radius // 4))