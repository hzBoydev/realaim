from src.settings import Settings

class Gun:
    def __init__(self):
        self.max_ammo = Settings.MAX_AMMO
        self.current_ammo = Settings.MAX_AMMO
        self.is_reloading = False
        self.reload_timer = 0
        self.reload_duration = 45

    def shoot(self) -> bool:
        if self.is_reloading:
            return False
        if self.current_ammo > 0:
            self.current_ammo -= 1
            return True
        return False

    def reload(self) -> None:
        if not self.is_reloading and self.current_ammo < self.max_ammo:
            self.is_reloading = True
            self.reload_timer = self.reload_duration

    def update(self) -> None:
        if self.is_reloading:
            self.reload_timer -= 1
            if self.reload_timer <= 0:
                self.current_ammo = self.max_ammo
                self.is_reloading = False