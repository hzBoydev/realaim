import cv2
import numpy as np
from typing import Tuple

class Camera:
    def __init__(self, webcam_id: int = 0, width: int = 640, height: int = 480):
        self.cap = cv2.VideoCapture(webcam_id)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
        
    def get_frame(self) -> Tuple[bool, np.ndarray]:
        ret, frame = self.cap.read()
        if ret:
            frame = cv2.flip(frame, 1)  # Efek cermin agar gerakan tangan intuitif
        return ret, frame

    def release(self) -> None:
        if self.cap.isOpened():
            self.cap.release()