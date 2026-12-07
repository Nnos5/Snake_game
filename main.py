# main.py
"""Boucle principale du jeu Snake Neon."""

import sys
import pygame

import settings
from snake import Snake
from food import Food
from ui import UI


# ─── États du jeu ──────────────────────────────────────
STATE_PLAYING = "playing"
STATE_PAUSED  = "paused"
STATE_OVER    = "over"


class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((settings.WIDTH, settings.HEIGHT))
        pygame.display.set_caption(settings.TITLE)
        self.clock = pygame.time.Clock()

        self.ui = UI()
        self.best_score = 0
        self.reset()

    # ─── Réinitialisation d'une partie ─────────────────
    def reset(self):
        self.snake = Snake()
        self.food = Food()
        self.food.spawn(self.snake)
        self.score = 0
        self.state = STATE_PLAYING
        self.move_interval = 1.0 / settings.INITIAL_SPEED  # secondes entre 2 moves
        self.move_timer = 0.0
        self.new_record = False

    # ─── Gestion des événements ────────────────────────
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.quit()

            if event.type == pygame.KEYDOWN:
                self._handle_key(event.key)

    def _handle_key(self, key):
        # Quitter
        if key == pygame.K_ESCAPE:
            self.quit()

        # En jeu
        if self.state == STATE_PLAYING:
            if key in (pygame.K_UP, pygame.K_w):
                self.snake.set_direction(settings.UP)
            elif key in (pygame.K_DOWN, pygame.K_s):
                self.snake.set_direction(settings.DOWN)
            elif key in (pygame.K_LEFT, pygame.K_a):
                self.snake.set_direction(settings.LEFT)
            elif key in (pygame.K_RIGHT, pygame.K_d):
                self.snake.set_direction(settings.RIGHT)
            elif key in (pygame.K_SPACE, pygame.K_p):
                self.state = STATE_PAUSED

        # En pause
        elif self.state == STATE_PAUSED:
            if key in (pygame.K_SPACE, pygame.K_p):
                self.state = STATE_PLAYING

        # Game over
        elif self.state == STATE_OVER:
            if key == pygame.K_RETURN:
                self.reset()

    # ─── Mise à jour logique ───────────────────────────
    def update(self, dt):
        if self.state != STATE_PLAYING:
            return

        self.food.update(dt)

        # Avance le serpent à intervalle régulier (indépendant des FPS)
        self.move_timer += dt
        if self.move_timer >= self.move_interval:
            self.move_timer -= self.move_interval
            self._step()

    def _step(self):
        """Un pas de jeu : le serpent avance d'une case."""
        self.snake.move()

        # Collisions
        if self.snake.collides_with_wall() or self.snake.collides_with_self():
            self._game_over()
            return

        # Mange-t-il la pomme ?
        if self.snake.head == self.food.cell:
            self.snake.grow()
            self.score += 1
            self._speed_up()
            self.food.spawn(self.snake)

    def _speed_up(self):
        """Accélère progressivement le serpent."""
        speed = settings.INITIAL_SPEED + self.score * settings.SPEED_INCREMENT
        speed = min(speed, settings.MAX_SPEED)
        self.move_interval = 1.0 / speed

    def _game_over(self):
        self.state = STATE_OVER
        if self.score > self.best_score:
            self.best_score = self.score
            self.new_record = True

    # ─── Dessin ────────────────────────────────────────
    def draw(self):
        self.screen.fill(settings.BG_COLOR)
        self._draw_grid()
        self.food.draw(self.screen)
        self._draw_snake()
        self.ui.draw_hud(self.screen, self.score, self.best_score)

        if self.state == STATE_PAUSED:
            self.ui.draw_pause(self.screen)
        elif self.state == STATE_OVER:
            self.ui.draw_game_over(self.screen, self.score,
                                   self.best_score, self.new_record)

        pygame.display.flip()

    def _draw_grid(self):
        for x in range(0, settings.WIDTH, settings.GRID_SIZE):
            pygame.draw.line(self.screen, settings.GRID_LINE_COLOR,
                             (x, 0), (x, settings.HEIGHT))
        for y in range(0, settings.HEIGHT, settings.GRID_SIZE):
            pygame.draw.line(self.screen, settings.GRID_LINE_COLOR,
                             (0, y), (settings.WIDTH, y))

    def _draw_snake(self):
        size = settings.GRID_SIZE
        for i, (col, row) in enumerate(self.snake.body):
            x = col * size
            y = row * size
            # Tête plus claire, corps plus foncé
            color = settings.SNAKE_HEAD if i == 0 else settings.SNAKE_BODY
            # Petit inset pour un rendu "segments" plus joli
            rect = pygame.Rect(x + 1, y + 1, size - 2, size - 2)
            pygame.draw.rect(self.screen, color, rect, border_radius=6)

    # ─── Boucle principale ─────────────────────────────
    def run(self):
        while True:
            # dt en secondes
            dt = self.clock.tick(settings.FPS) / 1000.0
            self.handle_events()
            self.update(dt)
            self.draw()

    def quit(self):
        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    Game().run()