# game.py
"""Logique d'une partie de Snake (solo ou côté versus)."""

import pygame
import settings
from snake import Snake
from food import Food
from particles import ParticleSystem


class GameSession:
    def __init__(self, speed_mode="Normal", x_offset=0,
                 start_col=None, start_row=None, keys=None,
                 head_color=None, body_color=None, sounds=None):
        mode = settings.SPEED_MODES[speed_mode]
        self.initial_speed = mode["initial"]
        self.max_speed = mode["max"]
        self.x_offset = x_offset
        self.keys = keys or {}
        self.sounds = sounds

        self.snake = Snake(start_col=start_col, start_row=start_row,
                           head_color=head_color, body_color=body_color)
        self.food = Food()
        self.food.spawn(self.snake)

        self.particles = ParticleSystem()

        self.score = 0
        self.state = settings.PLAY_PLAYING
        self.move_interval = 1.0 / self.initial_speed
        self.move_timer = 0.0

    # ─── Contrôles ─────────────────────────────────────
    def handle_key(self, key):
        if self.state == settings.PLAY_PLAYING:
            if self.keys:
                if key == self.keys.get("up"):
                    self.snake.set_direction(settings.UP)
                elif key == self.keys.get("down"):
                    self.snake.set_direction(settings.DOWN)
                elif key == self.keys.get("left"):
                    self.snake.set_direction(settings.LEFT)
                elif key == self.keys.get("right"):
                    self.snake.set_direction(settings.RIGHT)
            else:
                if key in (pygame.K_UP, pygame.K_w):
                    self.snake.set_direction(settings.UP)
                elif key in (pygame.K_DOWN, pygame.K_s):
                    self.snake.set_direction(settings.DOWN)
                elif key in (pygame.K_LEFT, pygame.K_a):
                    self.snake.set_direction(settings.LEFT)
                elif key in (pygame.K_RIGHT, pygame.K_d):
                    self.snake.set_direction(settings.RIGHT)
            if key in (pygame.K_SPACE, pygame.K_p):
                self.state = settings.PLAY_PAUSED
        elif self.state == settings.PLAY_PAUSED:
            if key in (pygame.K_SPACE, pygame.K_p):
                self.state = settings.PLAY_PLAYING

    # ─── Update ────────────────────────────────────────
    def update(self, dt):
        self.particles.update(dt)
        if self.state != settings.PLAY_PLAYING:
            return
        self.food.update(dt)
        self.move_timer += dt
        if self.move_timer >= self.move_interval:
            self.move_timer -= self.move_interval
            self._step()

    def _step(self):
        self.snake.move()
        if self.snake.collides_with_wall() or self.snake.collides_with_self():
            self.state = settings.PLAY_OVER
            if self.sounds:
                self.sounds.play("death")
            # burst de mort
            cx, cy = self.snake.head
            self.particles.emit(cx, cy, self.x_offset,
                                color=self.snake.head_color)
            return
        if self.snake.head == self.food.cell:
            # Particules + son avant de déplacer la pomme
            fx, fy = self.food.cell
            self.particles.emit(fx, fy, self.x_offset)
            if self.sounds:
                self.sounds.play("eat")
            self.snake.grow()
            self.score += 1
            self._speed_up()
            self.food.spawn(self.snake)

    def _speed_up(self):
        speed = self.initial_speed + self.score * settings.SPEED_INCREMENT
        speed = min(speed, self.max_speed)
        self.move_interval = 1.0 / speed

    @property
    def is_over(self):
        return self.state == settings.PLAY_OVER

    # ─── Dessin ────────────────────────────────────────
    def draw(self, surface):
        self._draw_grid(surface)
        self.food.draw(surface, x_offset=self.x_offset)
        self._draw_snake(surface)
        self.particles.draw(surface)

    def _draw_grid(self, surface):
        ox = self.x_offset
        for x in range(0, settings.PANEL_W + 1, settings.GRID_SIZE):
            pygame.draw.line(surface, settings.GRID_LINE_COLOR,
                             (ox + x, 0), (ox + x, settings.PANEL_H))
        for y in range(0, settings.PANEL_H + 1, settings.GRID_SIZE):
            pygame.draw.line(surface, settings.GRID_LINE_COLOR,
                             (ox, y), (ox + settings.PANEL_W, y))

    def _draw_snake(self, surface):
        size = settings.GRID_SIZE
        ox = self.x_offset
        for i, (col, row) in enumerate(self.snake.body):
            color = self.snake.head_color if i == 0 else self.snake.body_color
            rect = pygame.Rect(ox + col * size + 1, row * size + 1,
                               size - 2, size - 2)
            pygame.draw.rect(surface, color, rect, border_radius=6)