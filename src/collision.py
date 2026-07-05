import math
from src.target import Target
from src.crosshair import Crosshair

class CollisionDetector:
    @staticmethod
    def is_hit(crosshair: Crosshair, target: Target) -> bool:
        # Kalkulasi jarak Euclidean presisi dengan kompensasi entitas recoil offset
        distance = math.sqrt((crosshair.x - target.x) ** 2 + ((crosshair.y - crosshair.recoil_offset) - target.y) ** 2)
        return distance <= target.radius