# sounds.py
"""Sons générés par code (pas de fichiers externes)."""

import array
import math
import pygame

SAMPLE_RATE = 44100


def _make_sound(freq_start, freq_end, duration, volume=0.3):
    """Génère un petit bip avec un glissando de fréquence."""
    n = int(SAMPLE_RATE * duration)
    buf = array.array("h")
    for i in range(n):
        t = i / SAMPLE_RATE
        progress = i / n
        freq = freq_start + (freq_end - freq_start) * progress
        env = math.sin(math.pi * progress)  # fade in/out
        sample = int(32767 * volume * env *
                     math.sin(2 * math.pi * freq * t))
        buf.append(sample)
        buf.append(sample)  # stéréo
    return pygame.mixer.Sound(buffer=buf.tobytes())


class SoundBank:
    def __init__(self):
        try:
            pygame.mixer.pre_init(SAMPLE_RATE, -16, 2, 512)
            pygame.mixer.init()
            self.ok = True
        except pygame.error:
            self.ok = False
            return

        self.eat = _make_sound(660, 990, 0.08, 0.25)      # montée joyeuse
        self.death = _make_sound(330, 80, 0.35, 0.3)      # descente grave
        self.go = _make_sound(880, 1320, 0.15, 0.3)       # GO !
        self.beep = _make_sound(440, 440, 0.1, 0.2)       # 3,2,1

    def play(self, name):
        if not self.ok:
            return
        snd = getattr(self, name, None)
        if snd:
            snd.play()