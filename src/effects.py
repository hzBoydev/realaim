import pygame
from typing import List
from src.particles import Particle
from src.settings import Settings

class EffectsManager:
    def __init__(self):
        self.particles: List[Particle] = []
        self.floating_scores = []
        self.screen_shake_intensity = 0
        self.flash_alpha = 0

    def trigger_explosion(self, x: float, y: float, color: tuple) -> None:
        for _ in range(25):
            self.particles.append(Particle(x, y, color))
        self.screen_shake_intensity = 8

    def trigger_shoot_flash(self) -> None:
        self.flash_alpha = 60

    def add_floating_score(self, x: float, y: float, text: str, color: tuple = Settings.CYAN) -> None:
        self.floating_scores.append({"x": x, "y": y, "text": text, "alpha": 255, "color": color})

    def update(self) -> None:
        self.particles = [p for p in self.particles if p.update()]
        for fs in self.floating_scores:
            fs["y"] -= 1.5
            fs["alpha"] -= 6
        self.floating_scores = [fs for fs in self.floating_scores if fs["alpha"] > 0]
        
        if self.screen_shake_intensity > 0:
            self.screen_shake_intensity -= 1
        if self.flash_alpha > 0:
            self.flash_alpha -= 10

    def get_shake_offsets(self) -> tuple:
        import random
        if self.screen_shake_intensity > 0:
            dx = random.randint(-self.screen_shake_intensity, self.screen_shake_intensity)
            dy = random.randint(-self.screen_shake_intensity, self.screen_shake_intensity)
            return dx, dy
        return 0, 0

    def draw(self, surface: pygame.Surface, fonts: dict) -> None:
        for p in self.particles:
            p.draw(surface)
        for fs in self.floating_scores:
            f_surf = fonts["floating"].render(fs["text"], True, fs["color"])
            f_surf.set_alpha(fs["alpha"])
            surface.blit(f_surf, (int(fs["x"]), int(fs["y"])))
        if self.flash_alpha > 0:
            flash_surf = pygame.Surface((Settings.WIDTH, Settings.HEIGHT), pygame.SRCALPHA)
            flash_surf.fill((255, 255, 255, self.flash_alpha))
            surface.blit(flash_surf, (0, 0))