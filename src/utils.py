import pygame

class SoundLibrary:
    def __init__(self):
        pygame.mixer.init()
        self.sounds = {}
        
    def play(self, sound_name: str) -> None:
        if sound_name in self.sounds and self.sounds[sound_name] is not None:
            self.sounds[sound_name].play()