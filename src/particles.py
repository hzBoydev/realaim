import pygame
import random

class Particle:
    def __init__(self, x: float, y: float, color: tuple):
        self.x = x
        self.y = y
        self.color = color
        self.vx = random.uniform(-4, 4)
        self.vy = random.uniform(-4, 4)
        self.alpha = 255
        self.lifespan = random.randint(15, 30)

    def update(self) -> bool:
        self.x += self.vx
        self.y += self.vy
        self.alpha -= (255 / self.lifespan)
        return self.alpha > 0

    def draw(self, surface: pygame.Surface) -> None:
        if self.alpha > 0:
            p_surf = pygame.Surface((6, 6), pygame.SRCALPHA)
            p_surf.fill((*self.color, int(self.alpha)))
            surface.blit(p_surf, (int(self.x), int(self.y)))