import pygame

class Settings:
    # Screen Settings
    WIDTH: int = 1280
    HEIGHT: int = 720
    FPS: int = 60
    TITLE: str = "RealAim - AI Hand Tracking FPS Aim Trainer"
    
    # Cyber Neon Colors
    BLACK: tuple = (10, 10, 12)
    GREY_DARK: tuple = (30, 30, 35)
    CYAN: tuple = (0, 243, 255)
    BLUE_NEON: tuple = (0, 110, 255)
    MAGENTA: tuple = (255, 0, 128)
    WHITE: tuple = (240, 240, 255)
    RED: tuple = (255, 30, 30)
    GREEN: tuple = (0, 255, 120)
    
    # Hand Tracking Calibration
    SMOOTHING: float = 0.25  # Semakin kecil, semakin mulus tetapi sedikit menambah latensi
    WEBCAM_ID: int = 0
    FLIP_RAW_FRAME: bool = True
    
    # Gameplay Rules
    MAX_AMMO: int = 10
    GAME_DURATION: int = 60  # Detik
    
    # Game Modes Constants
    MODE_CLASSIC: str = "Classic"
    MODE_SPEED: str = "Speed"
    MODE_MOVING: str = "Moving Target"
    MODE_TINY: str = "Tiny Target"
    MODE_REACTION: str = "Reaction Test"
    MODE_TRACKING: str = "Tracking Mode"

    @staticmethod
    def init_fonts():
        pygame.font.init()
        return {
            "title": pygame.font.SysFont("Impact", 64),
            "hud": pygame.font.SysFont("Consolas", 22, bold=True),
            "ui": pygame.font.SysFont("Arial", 28, bold=True),
            "floating": pygame.font.SysFont("Arial", 20, bold=True)
        }