# main.py
"""Navigation entre les scènes du jeu Snake Neon."""

import sys
import random
import pygame

import settings
import storage
from game import GameSession
from ui import UI
from sounds import SoundBank


class App:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((settings.WIDTH, settings.HEIGHT))
        pygame.display.set_caption(settings.TITLE)
        self.clock = pygame.time.Clock()
        self.ui = UI()
        self.sounds = SoundBank()

        # Record solo sauvegardé
        self.best_score = storage.load_best_score()

        # État global
        self.scene = settings.SCENE_MENU
        self.menu_options = ["Jouer (Solo)", "2 Joueurs (Versus)", "Quitter"]
        self.menu_index = 0

        self.speed_index = 1
        self.speed_choice = settings.SPEED_MODE_NAMES[self.speed_index]

        self.names = ["", ""]
        self.name_active = 0
        self.two_players = False

        # Versus
        self.session_p1 = None
        self.session_p2 = None
        self.keys_p1 = dict(settings.VERSUS_KEYS_P1)
        self.keys_p2 = dict(settings.VERSUS_KEYS_P2_DEFAULT)
        self.key_actions = ["up", "down", "left", "right"]
        self.key_active_index = 0
        self.key_conflict_msg = None

        # Solo
        self.session = None
        self.scores = {}
        self.sparkle_time = 0.0
        self.countdown_timer = 0.0
        self.pending_scene = None
        self._result_kind = "winner"
        self.new_record = False

        # Serpent décoratif du menu
        self._init_menu_snake()

    # ─── Serpent décoratif du menu ─────────────────────
    def _init_menu_snake(self):
        start_col = random.randint(4, settings.COLS - 8)
        start_row = random.randint(4, settings.ROWS - 4)
        self.menu_snake = [(start_col - i, start_row) for i in range(6)]
        self.menu_snake_dir = random.choice([settings.LEFT, settings.RIGHT])
        self.menu_snake_timer = 0.0

    def _update_menu_snake(self, dt):
        self.menu_snake_timer += dt
        interval = 1.0 / settings.MENU_SNAKE_SPEED
        if self.menu_snake_timer < interval:
            return
        self.menu_snake_timer -= interval

        hx, hy = self.menu_snake[0]
        dx, dy = self.menu_snake_dir
        new_head = (hx + dx, hy + dy)

        # Bords → demi-tour
        if not (0 <= new_head[0] < settings.COLS):
            self.menu_snake_dir = (-dx, -dy)
            return
        self.menu_snake.insert(0, new_head)
        self.menu_snake.pop()

    # ─── Boucle principale ─────────────────────────────
    def run(self):
        while True:
            dt = self.clock.tick(settings.FPS) / 1000.0
            self._handle_events()
            self._update(dt)
            self._draw()

    # ─── Événements ────────────────────────────────────
    def _handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self._quit()
            if event.type == pygame.KEYDOWN:
                self._on_key(event)

    def _on_key(self, event):
        key = event.key
        scene = self.scene

        if scene == settings.SCENE_MENU:
            self._on_key_menu(key)
        elif scene == settings.SCENE_SPEED:
            self._on_key_speed(key)
        elif scene == settings.SCENE_NAMES:
            self._on_key_names(event)
        elif scene == settings.SCENE_VERSUS_KEYS:
            self._on_key_versus_keys(event)
        elif scene == settings.SCENE_COUNTDOWN:
            self._on_key_countdown(key)
        elif scene == settings.SCENE_PLAYING:
            self._on_key_playing(key)
        elif scene == settings.SCENE_RESULT:
            self._on_key_result(key)

    # ─── Menu ──────────────────────────────────────────
    def _on_key_menu(self, key):
        if key == pygame.K_UP:
            self.menu_index = (self.menu_index - 1) % len(self.menu_options)
        elif key == pygame.K_DOWN:
            self.menu_index = (self.menu_index + 1) % len(self.menu_options)
        elif key == pygame.K_RETURN:
            choice = self.menu_options[self.menu_index]
            if choice == "Quitter":
                self._quit()
            elif choice == "Jouer (Solo)":
                self.two_players = False
                self.scene = settings.SCENE_SPEED
            elif choice == "2 Joueurs (Versus)":
                self.two_players = True
                self.scene = settings.SCENE_SPEED

    # ─── Vitesse ───────────────────────────────────────
    def _on_key_speed(self, key):
        if key == pygame.K_UP:
            self.speed_index = (self.speed_index - 1) % len(settings.SPEED_MODE_NAMES)
        elif key == pygame.K_DOWN:
            self.speed_index = (self.speed_index + 1) % len(settings.SPEED_MODE_NAMES)
        elif key == pygame.K_ESCAPE:
            self.scene = settings.SCENE_MENU
        elif key == pygame.K_RETURN:
            self.speed_choice = settings.SPEED_MODE_NAMES[self.speed_index]
            if self.two_players:
                self.names = ["", ""]
                self.name_active = 0
                self.scene = settings.SCENE_NAMES
            else:
                self._begin_countdown("solo")

    # ─── Saisie des noms ───────────────────────────────
    def _on_key_names(self, event):
        key = event.key
        if key == pygame.K_ESCAPE:
            self.scene = settings.SCENE_SPEED
            return
        if key == pygame.K_RETURN:
            if self.names[self.name_active].strip() == "":
                self.names[self.name_active] = f"Joueur {self.name_active + 1}"
            if self.name_active == 0:
                self.name_active = 1
            else:
                self.key_active_index = 0
                self.key_conflict_msg = None
                self.scene = settings.SCENE_VERSUS_KEYS
            return
        if key == pygame.K_BACKSPACE:
            self.names[self.name_active] = self.names[self.name_active][:-1]
        else:
            char = event.unicode
            if char.isprintable() and len(self.names[self.name_active]) < 12:
                self.names[self.name_active] += char

    # ─── Config des touches joueur 2 ───────────────────
    def _on_key_versus_keys(self, event):
        key = event.key

        if key == pygame.K_ESCAPE:
            self.scene = settings.SCENE_NAMES
            return

        if key == pygame.K_RETURN:
            if self.key_active_index >= len(self.key_actions):
                self._begin_countdown("versus")
            return

        if self.key_active_index < len(self.key_actions):
            action = self.key_actions[self.key_active_index]

            if key in self.keys_p1.values():
                self.key_conflict_msg = "Touche déjà utilisée par Joueur 1 !"
                return
            for a, k in self.keys_p2.items():
                if k == key and a != action:
                    self.key_conflict_msg = "Touche déjà assignée !"
                    return

            self.keys_p2[action] = key
            self.key_conflict_msg = None
            self.key_active_index += 1

    # ─── Compte à rebours ──────────────────────────────
    def _begin_countdown(self, mode):
        self.countdown_timer = 0.0
        self.pending_scene = mode
        self.scene = settings.SCENE_COUNTDOWN
        self._last_countdown_label = None

    def _countdown_label(self):
        t = self.countdown_timer
        if t < 1.0:
            return "3", t
        elif t < 2.0:
            return "2", t - 1.0
        elif t < 3.0:
            return "1", t - 2.0
        else:
            return "GO !", (t - 3.0) / 0.5

    def _on_key_countdown(self, key):
        if key == pygame.K_ESCAPE:
            self.scene = settings.SCENE_MENU
            self.session = self.session_p1 = self.session_p2 = None

    # ─── Lancement ─────────────────────────────────────
    def _start_solo(self):
        self.session = GameSession(self.speed_choice, sounds=self.sounds)
        self.two_players = False
        self.scene = settings.SCENE_PLAYING

    def _start_versus(self):
        self.session_p1 = GameSession(
            self.speed_choice, x_offset=0,
            start_col=settings.COLS // 2 - 2,
            start_row=settings.ROWS // 2,
            keys=self.keys_p1, sounds=self.sounds,
            head_color=settings.SNAKE_HEAD,
            body_color=settings.SNAKE_BODY,
        )
        self.session_p2 = GameSession(
            self.speed_choice, x_offset=settings.PANEL_W,
            start_col=settings.COLS // 2 + 2,
            start_row=settings.ROWS // 2,
            keys=self.keys_p2, sounds=self.sounds,
            head_color=settings.SNAKE2_HEAD,
            body_color=settings.SNAKE2_BODY,
        )
        self.scene = settings.SCENE_PLAYING

    # ─── Jeu ───────────────────────────────────────────
    def _on_key_playing(self, key):
        if key == pygame.K_ESCAPE:
            self.scene = settings.SCENE_MENU
            self.session = self.session_p1 = self.session_p2 = None
            return

        if self.two_players:
            if self.session_p1:
                self.session_p1.handle_key(key)
            if self.session_p2:
                self.session_p2.handle_key(key)
        else:
            self.session.handle_key(key)

    def _end_game(self):
        if self.two_players:
            self.scores = {
                self.names[0]: self.session_p1.score if self.session_p1 else 0,
                self.names[1]: self.session_p2.score if self.session_p2 else 0,
            }
            self.scene = settings.SCENE_RESULT
            self._result_kind = "winner"
            self.sparkle_time = 0.0
        else:
            self.scores["Solo"] = self.session.score
            self.scene = settings.SCENE_RESULT
            self._result_kind = "solo_over"
            # Mise à jour du record
            if self.session.score > self.best_score:
                self.best_score = self.session.score
                self.new_record = True
                storage.save_best_score(self.best_score)
            else:
                self.new_record = False

    def _on_key_result(self, key):
        kind = getattr(self, "_result_kind", "winner")

        if kind == "solo_over":
            if key == pygame.K_RETURN:
                self._begin_countdown("solo")
            elif key == pygame.K_ESCAPE:
                self.scene = settings.SCENE_MENU
                self.session = None
            return

        if key == pygame.K_RETURN:
            self._begin_countdown("versus")
        elif key == pygame.K_ESCAPE:
            self.scene = settings.SCENE_MENU
            self.session_p1 = self.session_p2 = None

    # ─── Update ────────────────────────────────────────
    def _update(self, dt):
        if self.scene == settings.SCENE_MENU:
            self._update_menu_snake(dt)

        if self.scene == settings.SCENE_COUNTDOWN:
            self.countdown_timer += dt
            label, _ = self._countdown_label()
            if label != self._last_countdown_label:
                self._last_countdown_label = label
                self.sounds.play("go" if label == "GO !" else "beep")
            if self.countdown_timer >= settings.COUNTDOWN_DURATION:
                if self.pending_scene == "solo":
                    self._start_solo()
                elif self.pending_scene == "versus":
                    self._start_versus()
            return

        if self.scene == settings.SCENE_PLAYING:
            if self.two_players:
                if self.session_p1:
                    self.session_p1.update(dt)
                if self.session_p2:
                    self.session_p2.update(dt)
                p1_over = self.session_p1 is None or self.session_p1.is_over
                p2_over = self.session_p2 is None or self.session_p2.is_over
                if p1_over and p2_over:
                    self._end_game()
            else:
                if self.session:
                    self.session.update(dt)
                    if self.session.is_over:
                        self._end_game()

        elif self.scene == settings.SCENE_RESULT and getattr(self, "_result_kind", "") == "winner":
            self.sparkle_time += dt

    # ─── Draw ──────────────────────────────────────────
    def _draw(self):
        if self.scene == settings.SCENE_MENU:
            self.screen.fill(settings.BG_COLOR)
            self.ui.draw_menu_snake(self.screen, self.menu_snake)
            self.ui.draw_menu(self.screen, self.menu_options, self.menu_index)
            best = self.ui.font_hint.render(
                f"Record solo : {self.best_score}", True, settings.GOLD)
            self.screen.blit(best, (20, settings.HEIGHT - 40))

        elif self.scene == settings.SCENE_SPEED:
            self.screen.fill(settings.BG_COLOR)
            self.ui.draw_speed_menu(self.screen, settings.SPEED_MODE_NAMES, self.speed_index)

        elif self.scene == settings.SCENE_NAMES:
            self.screen.fill(settings.BG_COLOR)
            self.ui.draw_name_input(self.screen, self.names, self.name_active)

        elif self.scene == settings.SCENE_VERSUS_KEYS:
            self.screen.fill(settings.BG_COLOR)
            active_action = None
            if self.key_active_index < len(self.key_actions):
                active_action = self.key_actions[self.key_active_index]
            self.ui.draw_key_config(self.screen, self.keys_p2,
                                    active_action, self.key_conflict_msg)

        elif self.scene == settings.SCENE_COUNTDOWN:
            self.screen.fill(settings.BG_COLOR)
            if self.pending_scene == "versus":
                if self.session_p1:
                    self.session_p1.draw(self.screen)
                if self.session_p2:
                    self.session_p2.draw(self.screen)
                self.ui.draw_separator(self.screen)
            label, progress = self._countdown_label()
            self.ui.draw_countdown(self.screen, label, progress)

        elif self.scene == settings.SCENE_PLAYING:
            self.screen.fill(settings.BG_COLOR)
            if self.two_players:
                if self.session_p1:
                    self.session_p1.draw(self.screen)
                if self.session_p2:
                    self.session_p2.draw(self.screen)
                self.ui.draw_separator(self.screen)
                self._draw_versus_hud()
            else:
                if self.session:
                    self.session.draw(self.screen)
                    label = self.ui.font_score.render(
                        f"Solo   {self.session.score}   Best {self.best_score}",
                        True, settings.TEXT_ACCENT)
                    self.screen.blit(label, (20, 15))
                    if self.session.state == settings.PLAY_PAUSED:
                        self.ui.draw_pause(self.screen)

        elif self.scene == settings.SCENE_RESULT:
            self.screen.fill(settings.BG_COLOR)
            kind = getattr(self, "_result_kind", "winner")

            if kind == "solo_over":
                score = self.scores.get("Solo", 0)
                self.ui.draw_game_over(self.screen, score, self.best_score,
                                       new_record=self.new_record)
            elif kind == "winner":
                n1, n2 = self.names
                s1, s2 = self.scores.get(n1, 0), self.scores.get(n2, 0)
                if s1 > s2:
                    winner = n1
                elif s2 > s1:
                    winner = n2
                else:
                    winner = "ÉGALITÉ"
                self.ui.draw_winner(self.screen, winner, self.scores,
                                    self.sparkle_time)

        pygame.display.flip()

    def _draw_versus_hud(self):
        if self.session_p1:
            l1 = self.ui.font_score.render(
                f"{self.names[0]}   {self.session_p1.score}",
                True, settings.SNAKE_HEAD)
            self.screen.blit(l1, (20, 15))
            if self.session_p1.is_over:
                dead = self.ui.font_hint.render("MORT", True, settings.FOOD_COLOR)
                self.screen.blit(dead, (20, 50))
        if self.session_p2:
            l2 = self.ui.font_score.render(
                f"{self.names[1]}   {self.session_p2.score}",
                True, settings.SNAKE2_HEAD)
            self.screen.blit(l2, (settings.PANEL_W + 20, 15))
            if self.session_p2.is_over:
                dead = self.ui.font_hint.render("MORT", True, settings.FOOD_COLOR)
                self.screen.blit(dead, (settings.PANEL_W + 20, 50))

    def _quit(self):
        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    App().run()