import numpy as np
from typing import List

class GestureRecognizer:
    def __init__(self, pinch_threshold: float = 0.04, open_palm_threshold: float = 0.35, fist_threshold: float = 0.08):
        self.pinch_threshold = pinch_threshold
        self.open_palm_threshold = open_palm_threshold
        self.fist_threshold = fist_threshold
        self.was_pinching = False

    def check_gestures(self, landmarks: List) -> str:
        if not landmarks:
            return "None"

        wrist = np.array([landmarks[0].x, landmarks[0].y, landmarks[0].z])
        thumb_tip = np.array([landmarks[4].x, landmarks[4].y, landmarks[4].z])
        index_tip = np.array([landmarks[8].x, landmarks[8].y, landmarks[8].z])
        
        middle_tip = np.array([landmarks[12].x, landmarks[12].y, landmarks[12].z])
        ring_tip = np.array([landmarks[16].x, landmarks[16].y, landmarks[16].z])
        pinky_tip = np.array([landmarks[20].x, landmarks[20].y, landmarks[20].z])

        # 1. Gesture Pinch (Menembak)
        pinch_dist = np.linalg.norm(thumb_tip - index_tip)
        is_pinching = pinch_dist < self.pinch_threshold
        
        shoot_triggered = False
        if is_pinching and not self.was_pinching:
            shoot_triggered = True
        self.was_pinching = is_pinching

        if shoot_triggered:
            return "Pinch"

        # 2. Open Palm (Pause) vs Fist (Reload) berdasarkan rata-rata jarak jari ke pergelangan
        finger_tips = [index_tip, middle_tip, ring_tip, pinky_tip]
        avg_dist_to_wrist = np.mean([np.linalg.norm(tip - wrist) for tip in finger_tips])

        if avg_dist_to_wrist > self.open_palm_threshold:
            return "OpenPalm"
        elif avg_dist_to_wrist < self.fist_threshold:
            return "Fist"

        return "None"