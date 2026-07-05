import pygame
import cv2
import sys
import random
import math
from src.hand_tracker import HandTracker

class RealAimGame:
    def __init__(self):
        pygame.init()
        self.screen_width = 1280
        self.screen_height = 720
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("RealAim - AI Hand Tracking FPS Aim Trainer")
        
        self.clock = pygame.time.Clock()
        self.running = True
        
        # State Baru: "MENU", "SELECT_DIFFICULTY", "TRAINING_FIELD"
        self.state = "MENU"
        self.difficulty = "NORMAL" # Pilihan: NORMAL, MEDIUM, HARD
        
        self.tracker = HandTracker()
        self.cap = cv2.VideoCapture(2) # Sesuaikan indeks Camera (1 atau 2)
        
        # Font & Warna
        self.title_font = pygame.font.SysFont("Arial", 64, bold=True)
        self.btn_font = pygame.font.SysFont("Arial", 32, bold=True)
        self.ui_font = pygame.font.SysFont("Arial", 28, bold=True)
        self.cyan = (0, 255, 255)
        self.blue = (0, 100, 255)
        self.dark_blue = (0, 50, 150)
        self.white = (255, 255, 255)
        self.black = (15, 15, 15)
        self.green = (46, 204, 113)
        self.orange = (230, 126, 34)
        self.red = (231, 76, 60)
        
        # Tombol Menu Utama
        self.btn_width = 400
        self.btn_height = 60
        self.btn_x = (self.screen_width - self.btn_width) // 2
        self.training_field_btn = pygame.Rect(self.btn_x, 300, self.btn_width, self.btn_height)
        self.leaderboard_btn = pygame.Rect(self.btn_x, 400, self.btn_width, self.btn_height)
        self.exit_btn = pygame.Rect(self.btn_x, 500, self.btn_width, self.btn_height)

        # Tombol Menu Tingkat Kesulitan
        self.diff_btn_width = 300
        self.diff_btn_x = (self.screen_width - self.diff_btn_width) // 2
        self.normal_btn = pygame.Rect(self.diff_btn_x, 280, self.diff_btn_width, self.btn_height)
        self.medium_btn = pygame.Rect(self.diff_btn_x, 370, self.diff_btn_width, self.btn_height)
        self.hard_btn = pygame.Rect(self.diff_btn_x, 460, self.diff_btn_width, self.btn_height)
        self.back_btn = pygame.Rect(self.diff_btn_x, 550, self.diff_btn_width, self.btn_height)

        self.score = 0
        self.target_radius = 30
        self.target_x = self.screen_width // 2
        self.target_y = self.screen_height // 2
        
        # Variabel Timer untuk Level Medium & Hard
        self.target_spawn_time = 0 

        try:
            self.bg_aimlabs = pygame.image.load("assets/bg_room.png").convert()
            self.bg_aimlabs = pygame.transform.scale(self.bg_aimlabs, (self.screen_width, self.screen_height))
            
            self.target_img = pygame.image.load("assets/target_ball.png").convert_alpha()
            self.target_img = pygame.transform.scale(self.target_img, (self.target_radius * 2, self.target_radius * 2))
            
            self.gun_img = pygame.image.load("assets/fps_gun.png").convert_alpha()
            self.gun_img = pygame.transform.scale(self.gun_img, (400, 400))
        except Exception as e:
            print("\n!!! ERROR MEMUAT ASET !!!")
            print(f"Pesan Error: {e}\n")
            self.bg_aimlabs = None
            self.target_img = None
            self.gun_img = None

    def spawn_target(self):
        """Memindahkan target ke lokasi acak baru di layar"""
        padding = 100
        self.target_x = random.randint(padding, self.screen_width - padding)
        self.target_y = random.randint(padding, self.screen_height - padding)
        # Catat waktu kemunculan target baru (dalam milidetik)
        self.target_spawn_time = pygame.time.get_ticks()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    mouse_pos = pygame.mouse.get_pos()
                    
                    # Logika Klik di MENU UTAMA
                    if self.state == "MENU":
                        if self.training_field_btn.collidepoint(mouse_pos):
                            self.state = "SELECT_DIFFICULTY"
                        elif self.exit_btn.collidepoint(mouse_pos):
                            self.running = False
                            
                    # Logika Klik di MENU TINGKAT KESULITAN
                    elif self.state == "SELECT_DIFFICULTY":
                        if self.normal_btn.collidepoint(mouse_pos):
                            self.difficulty = "NORMAL"
                            self.state = "TRAINING_FIELD"
                            self.score = 0
                            self.spawn_target()
                        elif self.medium_btn.collidepoint(mouse_pos):
                            self.difficulty = "MEDIUM"
                            self.state = "TRAINING_FIELD"
                            self.score = 0
                            self.spawn_target()
                        elif self.hard_btn.collidepoint(mouse_pos):
                            self.difficulty = "HARD"
                            self.state = "TRAINING_FIELD"
                            self.score = 0
                            self.spawn_target()
                        elif self.back_btn.collidepoint(mouse_pos):
                            self.state = "MENU"

    def draw_menu(self):
        self.screen.fill(self.black)
        title_text = self.title_font.render("REALAIM", True, self.cyan)
        self.screen.blit(title_text, title_text.get_rect(center=(self.screen_width // 2, 150)))
        
        mouse_pos = pygame.mouse.get_pos()
        for btn, text in [(self.training_field_btn, "TRAINING FIELD"), 
                        (self.leaderboard_btn, "LEADERBOARD"), 
                        (self.exit_btn, "EXIT SYSTEM")]:
            color = self.dark_blue if btn.collidepoint(mouse_pos) else self.blue
            pygame.draw.rect(self.screen, color, btn, border_radius=5)
            pygame.draw.rect(self.screen, self.cyan, btn, 2, border_radius=5)
            btn_text = self.btn_font.render(text, True, self.white)
            self.screen.blit(btn_text, btn_text.get_rect(center=btn.center))

    def draw_difficulty_menu(self):
        self.screen.fill(self.black)
        title_text = self.title_font.render("SELECT DIFFICULTY", True, self.white)
        self.screen.blit(title_text, title_text.get_rect(center=(self.screen_width // 2, 150)))
        
        mouse_pos = pygame.mouse.get_pos()
        
        # Konfigurasi warna tombol berdasarkan tingkat kesulitan
        buttons = [
            (self.normal_btn, "NORMAL", self.green),
            (self.medium_btn, "MEDIUM", self.orange),
            (self.hard_btn, "HARD", self.red),
            (self.back_btn, "BACK TO MENU", (100, 100, 100))
        ]
        
        for btn, text, base_color in buttons:
            # Beri efek sedikit lebih gelap jika mouse hovering
            color = [max(0, c - 40) for c in base_color] if btn.collidepoint(mouse_pos) else base_color
            pygame.draw.rect(self.screen, color, btn, border_radius=5)
            pygame.draw.rect(self.screen, self.white, btn, 1, border_radius=5)
            btn_text = self.btn_font.render(text, True, self.white)
            self.screen.blit(btn_text, btn_text.get_rect(center=btn.center))

    def play_training_field(self):
        # 1. Gambar Latar Belakang Ruangan Grid 3D
        if self.bg_aimlabs:
            self.screen.blit(self.bg_aimlabs, (0, 0))
        else:
            self.screen.fill((40, 40, 40))
        
        current_time = pygame.time.get_ticks()
        
        # LOGIKA TIMER LEVEL TINGKAT KESULITAN
        # Hitung sisa waktu target sebelum berpindah lokasi otomatis
        if self.difficulty == "MEDIUM":
            # 5000 milidetik = 5 detik
            if current_time - self.target_spawn_time >= 5000:
                self.spawn_target()
        elif self.difficulty == "HARD":
            # 3000 milidetik = 3 detik
            if current_time - self.target_spawn_time >= 3000:
                self.spawn_target()
        
        # Baca kamera di background untuk sensor tracking jari
        ret, frame = self.cap.read()
        cursor_x, cursor_y = self.screen_width // 2, self.screen_height // 2
        
        if ret:
            landmarks = self.tracker.process_frame(frame)
            if landmarks:
                # STABILISASI BIDIKAN: Gunakan Landmark 5 (Pangkal Jari Telunjuk)
                poros_jari = landmarks[5]
                cursor_x = int((1 - poros_jari.x) * self.screen_width)
                cursor_y = int(poros_jari.y * self.screen_height)
                
                # DETEKSI TEMBAKAN: Deteksi Tekukan Jari Telunjuk (Trigger Pull)
                index_tip_y = landmarks[8].y
                index_pip_y = landmarks[6].y
                
                if index_tip_y > index_pip_y:
                    if not hasattr(self, 'is_shooting') or not self.is_shooting:
                        print(f"DOR! (Level: {self.difficulty})")
                        hit_distance = math.sqrt((cursor_x - self.target_x)**2 + (cursor_y - self.target_y)**2)
                        
                        if hit_distance <= self.target_radius:
                            print("TARGET HANCUR!")
                            # Kalkulasi skor ekstra berdasarkan level kesulitan
                            if self.difficulty == "NORMAL": self.score += 1
                            elif self.difficulty == "MEDIUM": self.score += 2
                            elif self.difficulty == "HARD": self.score += 3
                            
                            self.spawn_target()
                        self.is_shooting = True
                else:
                    self.is_shooting = False

        # 2. Gambar Target Bola Cyan 3D
        if self.target_img:
            self.screen.blit(self.target_img, (self.target_x - self.target_radius, self.target_y - self.target_radius))
        else:
            pygame.draw.circle(self.screen, (0, 220, 220), (self.target_x, self.target_y), self.target_radius)
            pygame.draw.circle(self.screen, (100, 255, 255), (self.target_x - 5, self.target_y - 5), self.target_radius - 10)

        # 3. Gambar Senjata Pistol Mengikuti Jari
        if self.gun_img:
            self.screen.blit(self.gun_img, (cursor_x - 200, self.screen_height - 380)) 
        
        # 4. Gambar Crosshair Target
        pygame.draw.circle(self.screen, (255, 0, 0), (cursor_x, cursor_y), 4)
        pygame.draw.circle(self.screen, (255, 255, 255), (cursor_x, cursor_y), 12, 1)

        # 5. Tampilkan UI HUD Atas (Menampilkan Skor & Mode Aktif)
        pygame.draw.polygon(self.screen, (20, 24, 54), [(400, 0), (880, 0), (850, 55), (430, 55)])
        
        hud_text = f"{self.difficulty} | PTS: {self.score * 10}"
        score_text = self.ui_font.render(hud_text, True, self.white)
        self.screen.blit(score_text, (self.screen_width // 2 - 100, 12))
        
        # Tampilkan visual countdown sisa waktu pada mode Medium/Hard
        if self.difficulty != "NORMAL":
            limit = 5000 if self.difficulty == "MEDIUM" else 3000
            elapsed = current_time - self.target_spawn_time
            remaining_sec = max(0.0, (limit - elapsed) / 1000.0)
            time_text = self.ui_font.render(f"NEXT IN: {remaining_sec:.1f}s", True, self.cyan)
            self.screen.blit(time_text, (40, 20))
        
        info_text = self.ui_font.render("ESC untuk Kembali", True, (150, 150, 150))
        self.screen.blit(info_text, (self.screen_width - 250, 20))

        # Deteksi tombol kembali ke menu pilihan tingkat kesulitan
        keys = pygame.key.get_pressed()
        if keys[pygame.K_ESCAPE]:
            self.state = "SELECT_DIFFICULTY"

    def run(self):
        while self.running:
            self.handle_events()
            if self.state == "MENU":
                self.draw_menu()
            elif self.state == "SELECT_DIFFICULTY":
                self.draw_difficulty_menu()
            elif self.state == "TRAINING_FIELD":
                self.play_training_field()
            pygame.display.flip()
            self.clock.tick(60)
            
        self.cap.release()
        pygame.quit()
        sys.exit()