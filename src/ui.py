import pygame
from typing import Dict
from src.settings import Settings

class UI:
    @staticmethod
    def draw_text(surface: pygame.Surface, text: str, font: pygame.font.Font, color: tuple, x: int, y: int, center: bool = False) -> pygame.Rect:
        text_surface = font.render(text, True, color)
        rect = text_surface.get_rect()
        if center:
            rect.center = (x, y)
        else:
            rect.topleft = (x, y)
        surface.blit(text_surface, rect)
        return rect

    @staticmethod
    def draw_button(surface: pygame.Surface, text: str, font: pygame.font.Font, x: int, y: int, w: int, h: int, is_hovered: bool) -> pygame.Rect:
        color = Settings.CYAN if is_hovered else Settings.BLUE_NEON
        bg_alpha = 50 if is_hovered else 20
        btn_surf = pygame.Surface((w, h), pygame.SRCALPHA)
        btn_surf.fill((*color, bg_alpha))
        surface.blit(btn_surf, (x, y))
        pygame.draw.rect(surface, color, (x, y, w, h), 2, border_radius=3)
        UI.draw_text(surface, text, font, Settings.WHITE, x + w // 2, y + h // 2, center=True)
        return pygame.Rect(x, y, w, h)

    @staticmethod
    def draw_hud(surface: pygame.Surface, stats: Dict, fonts: Dict) -> None:
        pygame.draw.rect(surface, Settings.GREY_DARK, (0, 0, Settings.WIDTH, 50))
        pygame.draw.line(surface, Settings.CYAN, (0, 50), (Settings.WIDTH, 50), 2)
        hud_text = (
            f"SCORE: {stats['score']} | ACC: {stats['accuracy']:.1f}% | "
            f"COMBO: {stats['combo']} | AMMO: {stats['ammo']}/{Settings.MAX_AMMO} | "
            f"TIME: {int(stats['time_left'])}s | FPS: {int(stats['fps'])}"
        )
        UI.draw_text(surface, hud_text, fonts["hud"], Settings.CYAN, 20, 12)