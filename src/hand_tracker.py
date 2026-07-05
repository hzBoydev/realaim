import mediapipe as mp
import os
import time

class HandTracker:
    def __init__(self):
        # 1. Gunakan mp.tasks, bukan mp.solutions
        self.BaseOptions = mp.tasks.BaseOptions
        self.HandLandmarker = mp.tasks.vision.HandLandmarker
        self.HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
        self.VisionRunningMode = mp.tasks.vision.RunningMode

        # 2. Setup opsi untuk deteksi tangan (Modus LIVE_STREAM cocok untuk Pygame)
        model_path = 'hand_landmarker.task' # Nama file model cetakan Google
        
        # Pastikan file model didownload jika belum ada
        options = self.HandLandmarkerOptions(
            base_options=self.BaseOptions(model_asset_path=model_path),
            running_mode=self.VisionRunningMode.LIVE_STREAM,
            num_hands=2,
            min_hand_detection_confidence=0.5,
            min_hand_presence_confidence=0.5,
            min_tracking_confidence=0.5,
            result_callback=self._save_result # Fungsi callback untuk menangkap hasil deteksi
        )
        
        self.landmarker = self.HandLandmarker.create_from_options(options)
        self.latest_result = None

    def _save_result(self, result, output_image, timestamp_ms):
        # Callback untuk menyimpan hasil deteksi secara asynchronous
        self.latest_result = result

    def process_frame(self, frame):
        """
        Memproses frame gambar dari OpenCV/kamera untuk mendeteksi tangan
        """
        # 1. MediaPipe Tasks butuh objek mp.Image
        # Pastikan frame dikonversi dari BGR (OpenCV) ke RGB
        import cv2
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame_rgb)
        
        # 2. Karena menggunakan LIVE_STREAM, kita wajib mengirimkan timestamp (dalam milidetik)
        timestamp_ms = int(time.time() * 1000)
        
        # 3. Panggil landmarker menggunakan arsitektur baru
        self.landmarker.detect_async(mp_image, timestamp_ms)
        
        # 4. Kembalikan hasil koordinat tangan jika berhasil dideteksi
        # (Data ini ditangkap secara otomatis oleh fungsi _save_result yang kita buat kemarin)
        if self.latest_result and self.latest_result.hand_landmarks:
            # Mengembalikan koordinat tangan pertama yang terdeteksi
            return self.latest_result.hand_landmarks[0]
            
        return None