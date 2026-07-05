import pygame
import random
from src.settings import Settings

class Target:
    def __init__(self, mode: str = Settings.MODE_CLASSIC):
        self.mode = mode
        self.radius = 35
        if mode == Settings.MODE_TINY:
            self.radius = 16
            
        self.x = random.randint(self.radius + 100, Settings.WIDTH - self.radius - 100)
        self.y = random.randint(self.radius + 100, Settings.HEIGHT - self.radius - 100)
        
        self.target_type = random.choice(["Core", "Drone", "Virus", "Malware"])
        self.base_color = Settings.MAGENTA
        
        if self.target_type == "Virus":
            self.base_color = Settings.RED
        elif self.target_type == "Drone":
            self.base_color = Settings.BLUE_NEON

        # Konfigurasi pergerakan objek
        self.dx = random.choice([-3, -2, 2, 3]) if mode in [Settings.MODE_MOVING, Settings.MODE_TRACKING] else 0
        self.dy = random.choice([-3, -2, 2, 3]) if mode in [Settings.MODE_MOVING, Settings.MODE_TRACKING] else 0
        
        self.tracking_duration_needed = 2.0
        self.tracked_time = 0.0
        self.spawn_time = pygame.time.get_ticks()

    def update(self, dt: float) -> None:
        self.x += self.dx
        self.y += self.dy
        
        # Validasi pentalan dinding batas layar
        if self.x - self.radius < 0 or self.x + self.radius > Settings.WIDTH:
            self.dx *= -1
        if self.y - self.radius < 0 or self.y + self.radius > Settings.HEIGHT:
            self.dy *= -1

    def draw(self, surface: pygame.Surface) -> None:
        # Desain target fungsional bertema siber hologram prosedural
        pygame.draw.circle(surface, self.base_color, (int(self.x), int(self.y)), self.radius, 2)
        pygame.draw.circle(surface, Settings.WHITE, (int(self.x), int(self.y)), int(self.radius * 0.4), 0)
        pygame.draw.circle(surface, self.base_color, (int(self.x), int(self.y)), int(self.radius * 0.7), 1)
        pygame.draw.line(surface, self.base_color, (int(self.x - self.radius), int(self.y)), (int(self.x + self.radius), int(self.y)), 1)
        pygame.draw.line(surface, self.base_color, (int(self.x), int(self.y - self.radius)), (int(self.x), int(self.y + self.radius)), 1)