# settings.py
"""Configuration globale du jeu Snake Neon."""

import pygame

# ─── Fenêtre ───────────────────────────────────────────
PANEL_W, PANEL_H = 800, 600
WIDTH, HEIGHT = PANEL_W * 2, PANEL_H
TITLE = "Snake Neons"
FPS = 60

# ─── Grille ────────────────────────────────────────────
GRID_SIZE = 25
COLS = PANEL_W // GRID_SIZE
ROWS = PANEL_H // GRID_SIZE

# ─── Couleurs ──────────────────────────────────────────
BG_COLOR        = (10, 10, 20)
GRID_COLOR      = (25, 25, 40)
GRID_LINE_COLOR = (35, 35, 55)

SNAKE_HEAD      = (0, 255, 180)
SNAKE_BODY      = (0, 200, 140)

SNAKE2_HEAD     = (255, 80, 200)   # ⭐ joueur 2 : magenta
SNAKE2_BODY     = (200, 60, 160)

FOOD_COLOR      = (255, 60, 90)
FOOD_GLOW       = (255, 60, 90, 80)

TEXT_COLOR      = (230, 230, 250)
TEXT_ACCENT     = (0, 255, 180)
TEXT_DIM        = (120, 120, 150)

BTN_NORMAL      = (30, 30, 50)
BTN_SELECTED    = (0, 255, 180)
BTN_TEXT        = (230, 230, 250)
BTN_TEXT_SEL    = (10, 10, 20)
GOLD            = (255, 215, 0)
SPARKLE         = (255, 255, 200)

# ─── Gameplay ──────────────────────────────────────────
INITIAL_SPEED   = 8
SPEED_INCREMENT = 0.3
MAX_SPEED       = 20
INITIAL_LENGTH  = 3

# ─── Modes de vitesse ──────────────────────────────────
SPEED_MODES = {
    "Lent":   {"initial": 6,  "max": 14, "label": "LENT    ~ ~ ~"},
    "Normal": {"initial": 8,  "max": 20, "label": "NORMAL  ~ ~ ~"},
    "Rapide": {"initial": 12, "max": 28, "label": "RAPIDE  ~ ~ ~"},
}
SPEED_MODE_NAMES = list(SPEED_MODES.keys())

# ─── Directions ────────────────────────────────────────
UP    = (0, -1)
DOWN  = (0, 1)
LEFT  = (-1, 0)
RIGHT = (1, 0)

# ─── Scènes ────────────────────────────────────────────
SCENE_MENU        = "menu"
SCENE_SPEED       = "speed"
SCENE_NAMES       = "names"
SCENE_VERSUS_KEYS = "versus_keys"
SCENE_COUNTDOWN   = "countdown"
SCENE_PLAYING     = "playing"
SCENE_RESULT      = "result"

# ─── États internes de partie ──────────────────────────
PLAY_PLAYING = "playing"
PLAY_PAUSED  = "paused"
PLAY_OVER    = "over"

# ─── Versus ────────────────────────────────────────────
VERSUS_KEYS_P1 = {
    "up":    pygame.K_w,
    "down":  pygame.K_s,
    "left":  pygame.K_a,
    "right": pygame.K_d,
}
VERSUS_KEYS_P2_DEFAULT = {
    "up":    pygame.K_UP,
    "down":  pygame.K_DOWN,
    "left":  pygame.K_LEFT,
    "right": pygame.K_RIGHT,
}

# ─── Compte à rebours ──────────────────────────────────
COUNTDOWN_DURATION = 3.5

# ─── Particules ────────────────────────────────────────
PARTICLE_COUNT   = 18
PARTICLE_LIFE    = 0.6
PARTICLE_SPEED   = 180
PARTICLE_SIZE    = 4

# ─── Sauvegarde ────────────────────────────────────────
RECORD_FILE = "record.json"

# ─── Écran titre animé ─────────────────────────────────
MENU_SNAKE_SPEED = 12.0   # cases/seconde du serpent décoratif