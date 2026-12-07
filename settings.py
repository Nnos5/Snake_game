# settings.py
"""Configuration globale du jeu Snake Neon."""

# ─── Fenêtre ───────────────────────────────────────────
WIDTH, HEIGHT = 800, 600
TITLE = "Snake Neon 🐍"
FPS = 60

# ─── Grille ────────────────────────────────────────────
GRID_SIZE = 25              # taille d'une cellule en pixels
COLS = WIDTH // GRID_SIZE   # nombre de colonnes
ROWS = HEIGHT // GRID_SIZE  # nombre de lignes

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