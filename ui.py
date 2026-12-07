# ui.py
"""Interface utilisateur : score, pause, game over."""
import random
import math
import pygame
import settings


class UI:
    def __init__(self):
        # Polices : on utilise les polices système pour éviter les assets
        self.font_title = pygame.font.SysFont("Arial", 48, bold=True)
        self.font_score = pygame.font.SysFont("Arial", 24, bold=True)
        self.font_hint  = pygame.font.SysFont("Arial", 18)

    # ─── HUD en jeu ────────────────────────────────────
    def draw_hud(self, surface, score, best):
        """Affiche le score et le meilleur score en haut."""
        score_text = self.font_score.render(f"SCORE  {score}", True, settings.TEXT_ACCENT)
        best_text  = self.font_score.render(f"BEST  {best}", True, settings.TEXT_DIM)

        surface.blit(score_text, (20, 15))
        surface.blit(best_text, (settings.WIDTH - best_text.get_width() - 20, 15))

    # ─── Écran de pause ────────────────────────────────
    def draw_pause(self, surface):
        self._dim(surface)
        self._center_text(surface, "PAUSE", self.font_title, settings.TEXT_ACCENT, -40)
        self._center_text(surface, "Espace pour reprendre", self.font_hint, settings.TEXT_DIM, 20)

    # ─── Écran de Game Over ────────────────────────────
    def draw_game_over(self, surface, score, best, new_record=False):
        self._dim(surface)

        self._center_text(surface, "GAME OVER", self.font_title, settings.FOOD_COLOR, -80)
        self._center_text(surface, f"Score : {score}", self.font_score, settings.TEXT_COLOR, -10)

        if new_record:
            self._center_text(surface, "🏆 NOUVEAU RECORD !", self.font_score, settings.TEXT_ACCENT, 30)
        else:
            self._center_text(surface, f"Meilleur : {best}", self.font_score, settings.TEXT_DIM, 30)

        self._center_text(surface, "Entrée pour rejouer  •  Échap pour quitter",
                          self.font_hint, settings.TEXT_DIM, 100)

    # ─── Helpers ───────────────────────────────────────
    def _dim(self, surface):
        """Assombrit l'écran pour faire ressortir le texte."""
        overlay = pygame.Surface((settings.WIDTH, settings.HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 160))
        surface.blit(overlay, (0, 0))

    def _center_text(self, surface, text, font, color, y_offset=0):
        """Rend un texte centré horizontalement avec un offset vertical."""
        rendered = font.render(text, True, color)
        x = (settings.WIDTH - rendered.get_width()) // 2
        y = (settings.HEIGHT - rendered.get_height()) // 2 + y_offset
        surface.blit(rendered, (x, y))


    # ─── Menu principal ────────────────────────────────
    def draw_menu(self, surface, options, selected):
        self._center_text(surface, "SNAKE NEON", self.font_title,
                          settings.TEXT_ACCENT, -160)
        start_y = settings.HEIGHT // 2 - 40
        for i, opt in enumerate(options):
            self._draw_button(surface, opt, start_y + i * 70,
                              selected == i)
        self._center_text(surface, "↑ ↓ pour choisir  •  Entrée pour valider",
                          self.font_hint, settings.TEXT_DIM, 220)

    def _draw_button(self, surface, text, y, is_selected):
        w, h = 320, 50
        x = (settings.WIDTH - w) // 2
        bg = settings.BTN_SELECTED if is_selected else settings.BTN_NORMAL
        fg = settings.BTN_TEXT_SEL if is_selected else settings.BTN_TEXT
        rect = pygame.Rect(x, y, w, h)
        pygame.draw.rect(surface, bg, rect, border_radius=12)
        if is_selected:
            pygame.draw.rect(surface, settings.SNAKE_HEAD, rect, 2, border_radius=12)
        label = self.font_score.render(text, True, fg)
        surface.blit(label, (x + (w - label.get_width()) // 2,
                             y + (h - label.get_height()) // 2))

    # ─── Choix de la vitesse ───────────────────────────
    def draw_speed_menu(self, surface, modes, selected):
        self._center_text(surface, "VITESSE", self.font_title,
                          settings.TEXT_ACCENT, -160)
        start_y = settings.HEIGHT // 2 - 40
        for i, name in enumerate(modes):
            label = settings.SPEED_MODES[name]["label"]
            self._draw_button(surface, label, start_y + i * 70,
                              selected == i)
        self._center_text(surface, "Entrée pour valider  •  Échap pour revenir",
                          self.font_hint, settings.TEXT_DIM, 220)

    # ─── Saisie des noms (2 joueurs) ───────────────────
    def draw_name_input(self, surface, names, active_index):
        self._center_text(surface, "NOMS DES JOUEURS", self.font_title,
                          settings.TEXT_ACCENT, -160)

        for i, name in enumerate(names):
            label_text = f"Joueur {i+1} :"
            is_active = (i == active_index)
            color = settings.SNAKE_HEAD if is_active else settings.TEXT_DIM

            # Ligne "Joueur X : nom"
            display = name + ("|" if is_active and (pygame.time.get_ticks() // 500) % 2 == 0 else "")
            full = f"{label_text}  {display}"
            rendered = self.font_score.render(full, True, color)
            x = (settings.WIDTH - rendered.get_width()) // 2
            y = settings.HEIGHT // 2 - 40 + i * 70
            surface.blit(rendered, (x, y))

        self._center_text(surface, "Tape le nom  •  Entrée pour valider",
                          self.font_hint, settings.TEXT_DIM, 220)

    # ─── Écran de fin de tour (1 joueur a fini) ────────
    def draw_turn_done(self, surface, name, score, is_last):
        self._dim(surface)
        self._center_text(surface, f"{name} a terminé !", self.font_title,
                          settings.TEXT_ACCENT, -60)
        self._center_text(surface, f"Score : {score}", self.font_score,
                          settings.TEXT_COLOR, 20)
        msg = "Entrée pour voir le résultat" if is_last else "Entrée : joueur suivant"
        self._center_text(surface, msg, self.font_hint,
                          settings.TEXT_DIM, 100)

    # ─── Écran de vainqueur (avec paillettes) ──────────
    
    def draw_winner(self, surface, winner_name, scores, sparkle_time):
        self._dim(surface)

        # Paillettes ✨
        random.seed(int(sparkle_time * 10))  # stable par frame-ish
        for _ in range(60):
            x = random.randint(0, settings.WIDTH)
            y = random.randint(0, settings.HEIGHT)
            r = random.randint(1, 3)
            alpha = random.randint(100, 255)
            sparkle = pygame.Surface((r * 2, r * 2), pygame.SRCALPHA)
            pygame.draw.circle(sparkle, (*settings.SPARKLE, alpha), (r, r), r)
            surface.blit(sparkle, (x, y))

        # Trophée
        self._draw_trophy(surface, settings.WIDTH // 2, settings.HEIGHT // 2 - 140)

        # Nom du vainqueur (ou égalité)
        if winner_name == "ÉGALITÉ":
            self._center_text(surface, "ÉGALITÉ !", self.font_title,
                              settings.GOLD, -50)
        else:
            self._center_text(surface, f"{winner_name} GAGNE !", self.font_title,
                              settings.GOLD, -50)

        # Scores des deux joueurs
        y = 30
        for name, score in scores.items():
            self._center_text(surface, f"{name} : {score}", self.font_score,
                              settings.TEXT_COLOR, y)
            y += 40

        self._center_text(surface, "Entrée pour rejouer  •  Échap pour le menu",
                          self.font_hint, settings.TEXT_DIM, 160)


    def _draw_trophy(self, surface, cx, cy):
        """Dessine un trophée vectoriel simple."""
        gold = settings.GOLD
        # Coupe
        cup = pygame.Rect(cx - 40, cy - 40, 80, 55)
        pygame.draw.rect(surface, gold, cup, border_radius=10)
        # Anses
        pygame.draw.circle(surface, gold, (cx - 45, cy - 20), 14, 4)
        pygame.draw.circle(surface, gold, (cx + 45, cy - 20), 14, 4)
        # Pied
        pygame.draw.rect(surface, gold, (cx - 8, cy + 15, 16, 25))
        # Base
        base = pygame.Rect(cx - 30, cy + 38, 60, 10)
        pygame.draw.rect(surface, gold, base, border_radius=4)


    # ─── Compte à rebours ──────────────────────────────
    def draw_countdown(self, surface, label, progress):
        """
        label    : "3", "2", "1", "GO !"
        progress : 0.0 → 1.0 à l'intérieur du segment courant (pour pulser)
        """
        self._dim(surface)

        # Cercle néon qui rétrécit
        cx, cy = settings.WIDTH // 2, settings.HEIGHT // 2
        max_radius = 140
        radius = int(max_radius * (1.0 - progress * 0.6))
        pygame.draw.circle(surface, settings.SNAKE_HEAD, (cx, cy), radius, 4)

        # Effet pulse sur la taille du texte
        import math
        scale = 1.0 + 0.15 * math.sin(progress * math.pi)
        base_size = 120
        size = int(base_size * scale)

        font = pygame.font.SysFont("Arial", size, bold=True)
        color = settings.GOLD if label == "GO !" else settings.TEXT_ACCENT
        rendered = font.render(label, True, color)
        x = cx - rendered.get_width() // 2
        y = cy - rendered.get_height() // 2
        surface.blit(rendered, (x, y))

    # ─── Config des touches du joueur 2 ────────────────
    def draw_key_config(self, surface, mapping, active_action, conflict_msg=None):
        self._center_text(surface, "TOUCHES DU JOUEUR 2", self.font_title,
                          settings.TEXT_ACCENT, -200)

        actions = ["up", "down", "left", "right"]
        labels = {"up": "Haut", "down": "Bas", "left": "Gauche", "right": "Droite"}

        start_y = settings.HEIGHT // 2 - 120
        for i, action in enumerate(actions):
            is_active = (action == active_action)
            key_name = pygame.key.name(mapping[action]).upper()
            color = settings.SNAKE_HEAD if is_active else settings.TEXT_COLOR
            text = f"{labels[action]} :  {key_name}"
            if is_active:
                text += "   < appuie sur une touche >"
            rendered = self.font_score.render(text, True, color)
            x = (settings.WIDTH - rendered.get_width()) // 2
            y = start_y + i * 50
            surface.blit(rendered, (x, y))

        if conflict_msg:
            self._center_text(surface, conflict_msg, self.font_hint,
                              settings.FOOD_COLOR, 140)

        self._center_text(surface, "Entrée pour valider  •  Échap pour annuler",
                          self.font_hint, settings.TEXT_DIM, 200)

    def draw_separator(self, surface):
        """Ligne verticale au centre de l'écran en mode versus."""
        pygame.draw.line(surface, settings.SNAKE_HEAD,
                         (settings.PANEL_W, 0),
                         (settings.PANEL_W, settings.HEIGHT), 3)


    # ─── Serpent décoratif pour le menu ────────────────
    def draw_menu_snake(self, surface, positions):
        """Dessine un serpent décoratif à partir d'une liste de cellules."""
        size = settings.GRID_SIZE
        for i, (col, row) in enumerate(positions):
            color = settings.SNAKE_HEAD if i == 0 else settings.SNAKE_BODY
            rect = pygame.Rect(col * size + 1, row * size + 1,
                               size - 2, size - 2)
            pygame.draw.rect(surface, color, rect, border_radius=6)