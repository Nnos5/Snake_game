# 🐍 Snake Neon

Un jeu **Snake** moderne en Python/Pygame, avec un design néon, un mode **solo** et un mode **versus** en écran splitté.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![Pygame](https://img.shields.io/badge/Pygame-2.6-green?logo=pygame)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## 📸 Aperçu

| Menu principal | Choix de la difficulté |
|---|---|
| ![Menu](assets/screenshots/menu.png) | ![Vitesse](assets/screenshots/vitesse.png) |

| Mode Solo | Mode Versus |
|---|---|
| ![Solo](assets/screenshots/solo.png) | ![Versus](assets/screenshots/versus.png) |

---

## ✨ Fonctionnalités

- 🎮 **Mode Solo** — 3 niveaux de difficulté (Lent, Normal, Rapide)
- 👥 **Mode Versus** — écran splitté, 2 joueurs **simultanément**
- ⌨️ **Touches configurables** pour le joueur 2 (détection de conflits)
- 🎬 **Compte à rebours** 3 · 2 · 1 · GO !
- 🏆 **Écran de victoire** avec trophée et paillettes
- 💾 **Sauvegarde du record solo** (`record.json`)
- ✨ **Particules** à chaque pomme mangée
- 🔊 **Sons synthétisés** (aucun fichier audio requis)
- 🎨 **Design néon** entièrement vectoriel
- 🐍 **Serpent animé** sur l'écran titre

---

## 🚀 Installation

### Prérequis

- Python 3.10+
- `pip`

### Étapes

```bash
# 1. Cloner le dépôt
git clone https://github.com/<ton-pseudo>/snake-neon.git
cd snake-neon

# 2. Créer un environnement virtuel
python3 -m venv venv
source venv/bin/activate        # Linux / macOS
# venv\Scripts\activate         # Windows

# 3. Installer les dépendances
pip install -r requirements.txt

# 4. Lancer le jeu
python3 main.py
🎮 Contrôles
Solo
Action	Touches
Diriger	⬆️ ⬇️ ⬅️ ➡️ ou W A S D
Pause	Espace / P
Quitter	Échap
Versus
Joueur 1 (gauche)	Joueur 2 (droite)
W A S D	Configurables au lancement (par défaut : flèches)
💡 Le joueur 2 choisit ses 4 touches avant chaque partie. Les conflits avec le joueur 1 sont bloqués.

🗂️ Structure du projet
text
snake-neon/
├── main.py            # Boucle principale et navigation entre scènes
├── settings.py        # Configuration globale (couleurs, vitesses, scènes)
├── game.py            # GameSession : logique d'une partie (solo ou versus)
├── snake.py           # Classe Snake
├── food.py            # Classe Food (pomme animée)
├── particles.py       # Système de particules
├── sounds.py          # Sons synthétisés (sans fichiers)
├── storage.py         # Sauvegarde du record solo (JSON)
├── ui.py              # Interface : menus, HUD, écrans de fin
├── assets/            # Ressources (images, polices)
├── screenshots/       # Captures d'écran pour la documentation
├── requirements.txt
└── README.md
🛠️ Technologies
Python 3 — langage

Pygame 2.6 — rendu, entrées, audio

JSON — sauvegarde du record

🤝 Contribuer
Les contributions sont bienvenues !

bash
git checkout -b feature/ma-fonctionnalite
git commit -m "feat: ajout de ma fonctionnalité"
git push origin feature/ma-fonctionnalite
Puis ouvre une Pull Request.

📜 Licence
Distribué sous licence MIT. Voir LICENSE pour plus d'informations.

👤 Auteur
Ndeuna Ngana Ousman Sinclair — @Nnos5

Fait avec ❤️ et beaucoup de néon.

text

---

## 🔧 À personnaliser avant le push

| Élément | Où | À remplacer par |
|---|---|---|
| `Nnos5` | https://github.com/Nnos5/Snake_game | Ton pseudo GitHub |
| `Ndeuna Ngana Ousman Sinclair` / `@Nnos5` | Section Auteur | Tes infos |
| Badge Python | `3.10+` | La version que tu utilises (3.13 d'après ton terminal) |
| Licence MIT | — | Ajoute un fichier `LICENSE` (voir ci-dessous) |

---

## 📜 Ajouter une licence MIT (recommandé pour GitHub)

```bash
# Génère un fichier LICENSE MIT (avec ton nom et l'année)
curl -s https://choosealicense.com/licenses/mit/ > /dev/null