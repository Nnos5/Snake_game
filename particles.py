# particles.py
"""Système de particules simple pour les effets de jeu."""

import random
import math
import pygame
import settings


class Particle:
    __slots__ = ("x", "y", "vx", "vy", "life", "max_life", "color", "size")

    def __init__(self, x, y, color):
        angle = random.uniform(0, math.tau)
        speed = random.uniform(0.4, 1.0) * settings.PARTICLE_SPEED
        self.x = x
        self.y = y
        self.vx = math.cos(angle) * speed
        self.vy = math.sin(angle) * speed
        self.max_life = settings.PARTICLE_LIFE
        self.life = self.max_life
        self.color = color
        self.size = settings.PARTICLE_SIZE


class ParticleSystem:
    def __init__(self):
        self.particles = []

    def emit(self, cell_x, cell_y, x_offset=0, color=None):
        """Émet un petit burst à la position d'une cellule de grille."""
        cx = cell_x * settings.GRID_SIZE + settings.GRID_SIZE // 2 + x_offset
        cy = cell_y * settings.GRID_SIZE + settings.GRID_SIZE // 2
        col = color or settings.FOOD_COLOR
        for _ in range(settings.PARTICLE_COUNT):
            self.particles.append(Particle(cx, cy, col))

    def update(self, dt):
        alive = []
        for p in self.particles:
            p.life -= dt
            if p.life <= 0:
                continue
            p.x += p.vx * dt
            p.y += p.vy * dt
            p.vx *= 0.96   # friction
            p.vy *= 0.96
            alive.append(p)
        self.particles = alive

    def draw(self, surface):
        for p in self.particles:
            t = max(0.0, p.life / p.max_life)
            alpha = int(255 * t)
            size = max(1, int(p.size * t))
            surf = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
            pygame.draw.circle(surf, (*p.color, alpha),
                               (size, size), size)
            surface.blit(surf, (p.x - size, p.y - size))