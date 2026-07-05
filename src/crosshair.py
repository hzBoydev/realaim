import pygame
from src.settings import Settings

class Crosshair:
    def __init__(self):
        self.x: float = Settings.WIDTH // 2
        self.y: float = Settings.HEIGHT // 2
        self.recoil_offset: float = 0.0
        self.hit_timer: int = 0
        self.color = Settings.CYAN

    def update(self, target_x: float, target_y: float) -> None:
        # Exponential Moving Average Smoothing agar bidikan halus
        self.x += (target_x - self.x) * Settings.SMOOTHING
        self.y += (target_y - self.y) * Settings.SMOOTHING
        
        if self.recoil_offset > 0:
            self.recoil_offset -= 1.5
        if self.hit_timer > 0:
            self.hit_timer -= 1
            self.color = Settings.GREEN
        else:
            self.color = Settings.CYAN

    def apply_recoil(self) -> None:
        self.recoil_offset = 12.0

    def trigger_hit_effect(self) -> None:
        self.hit_timer = 8

    def draw(self, surface: pygame.Surface) -> None:
        current_y = self.y - self.recoil_offset
        pygame.draw.circle(surface, self.color, (int(self.x), int(current_y)), 4)
        
        length = 15
        gap = 6
        # Garis bidik silang horizontal dan vertikal
        pygame.draw.line(surface, self.color, (int(self.x - length - gap), int(current_y)), (int(self.x - gap), int(current_y)), 2)
        pygame.draw.line(surface, self.color, (int(self.x + gap), int(current_y)), (int(self.x + length + gap), int(current_y)), 2)
        pygame.draw.line(surface, self.color, (int(self.x), int(current_y - length - gap)), (int(self.x), int(current_y - gap)), 2)
        pygame.draw.line(surface, self.color, (int(self.x), int(current_y + gap)), (int(self.x), int(current_y + length + gap)), 2)

        # Animasi hitmarker saat mengenai target
        if self.hit_timer > 0:
            hm_len = 8
            hm_gap = 10
            for dx, dy in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
                pygame.draw.line(
                    surface, Settings.GREEN,
                    (int(self.x + dx * hm_gap), int(current_y + dy * hm_gap)),
                    (int(self.x + dx * (hm_gap + hm_len)), int(current_y + dy * (hm_gap + hm_len))), 2
                )