# ui.py
"""Interface utilisateur : score, pause, game over."""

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