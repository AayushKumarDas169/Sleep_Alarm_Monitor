import cv2
import time
import os
import threading
import winsound
import keyboard
import customtkinter as ctk  # The premium UI engine
import tkinter as tk
# Initialize OpenCV's cascade classifiers
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye_tree_eyeglasses.xml')

# Set application global theme styling
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class PremiumSleepAlarmApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Window configuration
        self.title("Drowsiness Monitor Pro")
        self.geometry("480x560")
        self.configure(fg_color="#0F0F11")  # Deep premium minimalist backdrop
        self.resizable(False, False)

        # State management
        self.is_monitoring = False
        self.eye_closed_start_time = None
        self.cap = None

        # --- PREMIUM UI LAYOUT ---
        
        # 1. Header Title
        self.title_lbl = ctk.CTkLabel(
            self, text="Drowsiness Monitor Pro", 
            font=ctk.CTkFont(family="Segoe UI", size=20, weight="bold"),
            text_color="#FFFFFF"
        )
        self.title_lbl.pack(pady=(25, 15))

        # 2. Sleek Status Card Panel with Neon Border accents
        self.status_card = ctk.CTkFrame(self, fg_color="#16161A", corner_radius=12, height=90, border_color="#26262B", border_width=1)
        self.status_card.pack(fill=ctk.X, padx=30, pady=10)
        self.status_card.pack_propagate(False)

        self.status_lbl = ctk.CTkLabel(
            self.status_card, text="SYSTEM IDLE", 
            font=ctk.CTkFont(family="Segoe UI", size=15, weight="bold"),
            text_color="#8A8A93"
        )
        self.status_lbl.pack(expand=True)

        # 3. Settings Container Frame (Card Aesthetic)
        self.settings_card = ctk.CTkFrame(self, fg_color="#16161A", corner_radius=12, border_color="#26262B", border_width=1)
        self.settings_card.pack(fill=ctk.X, padx=30, pady=15, ipady=15)

        # Slider Block Layout
        self.slider_header_frame = ctk.CTkFrame(self.settings_card, fg_color="transparent")
        self.slider_header_frame.pack(fill=ctk.X, padx=20, pady=(15, 5))

        self.slider_lbl = ctk.CTkLabel(
            self.slider_header_frame, text="Sleep Timeout Trigger", 
            font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"),
            text_color="#FFFFFF"
        )
        self.slider_lbl.pack(side=tk.LEFT)

        self.slider_val_lbl = ctk.CTkLabel(
            self.slider_header_frame, text="2.0s", 
            font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"),
            text_color="#10B981"  # Emerald Green Accent
        )
        self.slider_val_lbl.pack(side=tk.RIGHT)

        self.timeout_slider = ctk.CTkSlider(
            self.settings_card, from_=1.0, to=5.0, number_of_steps=8,
            fg_color="#26262B", progress_color="#10B981", button_color="#10B981",
            button_hover_color="#059669", command=self.update_slider_label
        )
        self.timeout_slider.set(2.0)
        self.timeout_slider.pack(fill=ctk.X, padx=20, pady=(0, 20))

        # Premium Toggles (Custom Switch style checkboxes)
        self.pause_media_var = ctk.BooleanVar(value=True)
        self.pause_switch = ctk.CTkSwitch(
            self.settings_card, text="Auto-Pause Media Players", 
            variable=self.pause_media_var, font=ctk.CTkFont(family="Segoe UI", size=12),
            progress_color="#3B82F6", text_color="#E4E4E7"
        )
        self.pause_switch.pack(anchor=ctk.W, padx=20, pady=8)

        self.lock_pc_var = ctk.BooleanVar(value=False)
        self.lock_switch = ctk.CTkSwitch(
            self.settings_card, text="Force Lock Windows Workstation", 
            variable=self.lock_pc_var, font=ctk.CTkFont(family="Segoe UI", size=12),
            progress_color="#3B82F6", text_color="#E4E4E7"
        )
        self.lock_switch.pack(anchor=ctk.W, padx=20, pady=8)

        # 4. Premium CTA Buttons Panel
        self.btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.btn_frame.pack(pady=(25, 0))

        self.start_btn = ctk.CTkButton(
            self.btn_frame, text="START MONITORING", 
            font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"),
            fg_color="#10B981", hover_color="#059669", text_color="#000000",
            height=42, width=180, corner_radius=8, command=self.start_monitoring
        )
        self.start_btn.grid(row=0, column=0, padx=10)

        self.stop_btn = ctk.CTkButton(
            self.btn_frame, text="STOP", 
            font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"),
            fg_color="#26262B", hover_color="#3F3F46", text_color="#A1A1AA",
            height=42, width=110, corner_radius=8, command=self.stop_monitoring,
            state="disabled"
        )
        self.stop_btn.grid(row=0, column=1, padx=10)

        self.protocol("WM_DELETE_WINDOW", self.on_closing)

    def update_slider_label(self, val):
        self.slider_val_lbl.configure(text=f"{float(val):.1f}s")

    def start_monitoring(self):
        self.is_monitoring = True
        self.start_btn.configure(state="disabled", fg_color="#133527", text_color="#40755C")
        self.stop_btn.configure(state="normal", fg_color="#EF4444", hover_color="#DC2626", text_color="#FFFFFF")
        
        self.monitor_thread = threading.Thread(target=self.video_processing_loop, daemon=True)
        self.monitor_thread.start()

    def stop_monitoring(self):
        self.is_monitoring = False
        self.status_lbl.configure(text="SYSTEM IDLE", text_color="#8A8A93")
        self.status_card.configure(border_color="#26262B")
        self.start_btn.configure(state="normal", fg_color="#10B981", text_color="#000000")
        self.stop_btn.configure(state="disabled", fg_color="#26262B", text_color="#A1A1AA")
        if self.cap:
            self.cap.release()
        cv2.destroyAllWindows()

    def trigger_automation_payloads(self):
        if self.pause_media_var.get():
            try:
                keyboard.send("play/pause")
            except Exception:
                pass
            time.sleep(0.1)

        if self.lock_pc_var.get():
            os.system("rundll32.exe user32.dll,LockWorkStation")

    def video_processing_loop(self):
        self.cap = cv2.VideoCapture(0)
        import tkinter as tk  # Internal tracking flag map reference
        
        while self.is_monitoring and self.cap.isOpened():
            success, frame = self.cap.read()
            if not success:
                break

            frame = cv2.flip(frame, 1)
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            gray = cv2.equalizeHist(gray)

            faces = face_cascade.detectMultiScale(gray, scaleFactor=1.2, minNeighbors=5, minSize=(100, 100))
            current_status = "Closed"
            
            if len(faces) == 0:
                current_status = "No Face"
                self.eye_closed_start_time = None
            else:
                for (x, y, w, h) in faces:
                    cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
                    eye_roi_gray = gray[y + int(h*0.2):y + int(h*0.55), x:x+w]
                    eyes = eye_cascade.detectMultiScale(eye_roi_gray, scaleFactor=1.05, minNeighbors=14, minSize=(25, 25))

                    if len(eyes) >= 2:
                        current_status = "Open"
                        self.eye_closed_start_time = None

            limit = self.timeout_slider.get()
            
            # Update Dashboard state panels with high-fidelity branding highlights
            if current_status == "Open":
                self.status_lbl.configure(text="👀  ACTIVE & OBSERVING", text_color="#10B981")
                self.status_card.configure(border_color="#10B981")
            elif current_status == "No Face":
                self.status_lbl.configure(text="👤  USER DETECTION LOST", text_color="#F59E0B")
                self.status_card.configure(border_color="#F59E0B")
            elif current_status == "Closed":
                self.status_lbl.configure(text="⚠️  DROWSINESS DETECTED", text_color="#EF4444")
                self.status_card.configure(border_color="#EF4444")
                
                if self.eye_closed_start_time is None:
                    self.eye_closed_start_time = time.time()
                else:
                    duration = time.time() - self.eye_closed_start_time
                    if duration >= limit:
                        self.status_lbl.configure(text="🚨  WAKE UP IMPERATIVE!!", text_color="#FFFFFF")
                        self.status_card.configure(border_color="#DC2626")
                        self.trigger_automation_payloads()
                        winsound.Beep(2500, 350)

            cv2.imshow('Camera Pipeline Diagnostic Stream', frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        if self.cap:
            self.cap.release()
        cv2.destroyAllWindows()
        self.after(0, self.stop_monitoring)

    def on_closing(self):
        self.is_monitoring = False
        if self.cap:
            self.cap.release()
        cv2.destroyAllWindows()
        self.destroy()

if __name__ == "__main__":
    app = PremiumSleepAlarmApp()
    app.mainloop()