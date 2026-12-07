import pygame

# settings.py
"""Configuration globale du jeu Snake Neon."""

# ─── Fenêtre ───────────────────────────────────────────
PANEL_W, PANEL_H = 800, 600          # taille d'un côté
WIDTH, HEIGHT = PANEL_W * 2, PANEL_H # fenêtre doublée pour le versus
TITLE = "Snake Nnos "
FPS = 60

# ─── Grille (par panneau) ──────────────────────────────
GRID_SIZE = 25
COLS = PANEL_W // GRID_SIZE
ROWS = PANEL_H // GRID_SIZE

# ─── Mode versus ───────────────────────────────────────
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

# ─── Couleurs (palette néon) ───────────────────────────
# Format (R, G, B)
BG_COLOR        = (10, 10, 20)       # fond très sombre bleu nuit
GRID_COLOR      = (25, 25, 40)       # grille subtile
GRID_LINE_COLOR = (35, 35, 55)       # lignes de la grille

SNAKE_HEAD      = (0, 255, 180)      # tête cyan-vert néon
SNAKE_BODY      = (0, 200, 140)      # corps un peu plus sombre
SNAKE_GLOW      = (0, 255, 180, 60)  # halo (avec alpha)

FOOD_COLOR      = (255, 60, 90)      # pomme rouge néon
FOOD_GLOW       = (255, 60, 90, 80)  # halo pomme

TEXT_COLOR      = (230, 230, 250)
TEXT_ACCENT     = (0, 255, 180)
TEXT_DIM        = (120, 120, 150)

# ─── Gameplay ──────────────────────────────────────────
INITIAL_SPEED   = 8          # cases par seconde au départ
SPEED_INCREMENT = 0.3        # accélération par pomme mangée
MAX_SPEED       = 20         # vitesse max

INITIAL_LENGTH  = 3          # longueur de départ du serpent

# ─── Direction (vecteurs) ──────────────────────────────
UP    = (0, -1)
DOWN  = (0, 1)
LEFT  = (-1, 0)
RIGHT = (1, 0)

# ─── Modes de vitesse ──────────────────────────────────
SPEED_MODES = {
    "Lent":   {"initial": 6,  "max": 14, "label": "LENT    ~ ~ ~"},
    "Normal": {"initial": 8,  "max": 20, "label": "NORMAL  ~ ~ ~"},
    "Rapide": {"initial": 12, "max": 28, "label": "RAPIDE  ~ ~ ~"},
}
SPEED_MODE_NAMES = list(SPEED_MODES.keys())

# ─── États / scènes ────────────────────────────────────
SCENE_MENU      = "menu"
SCENE_SPEED     = "speed"
SCENE_NAMES     = "names"
SCENE_PLAYING   = "playing"
SCENE_RESULT    = "result"
SCENE_VERSUS_KEYS = "versus_keys"

# ─── États internes d'une partie ───────────────────────
PLAY_PLAYING = "playing"
PLAY_PAUSED  = "paused"
PLAY_OVER    = "over"

# ─── Couleurs UI supplémentaires ───────────────────────
BTN_NORMAL   = (30, 30, 50)
BTN_SELECTED = (0, 255, 180)
BTN_TEXT     = (230, 230, 250)
BTN_TEXT_SEL = (10, 10, 20)
GOLD         = (255, 215, 0)
SPARKLE      = (255, 255, 200)


# ─── États / scènes ────────────────────────────────────
SCENE_COUNTDOWN = "countdown"   

# Durée du compte à rebours (secondes) — 3, 2, 1, GO = 3.5s
COUNTDOWN_DURATION = 3.5


