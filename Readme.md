# 💤 Drowsiness Monitor Pro

A premium, high-fidelity desktop productivity application built with Python. Using advanced computer vision via OpenCV, the system continuously monitors user alertness in real-time. If the user falls asleep, the app dynamically handles audio alerts and executes smart operating system automation rules.

---

## ✨ Features
* **Premium Dark UI:** Designed with an ultra-modern, flat glassmorphism theme using `CustomTkinter`.
* **Dynamic Border Status:** The UI card borders flash neon-green, warning-amber, or alert-red instantly matching your live tracking state.
* **Configurable Sleep Timer:** Slide between 1.0 to 5.0 seconds directly from the dashboard to change system responsiveness.
* **Smart Automation Payload:**
  * **Auto-Pause Media:** Automatically freezes active YouTube videos, Spotify streams, or Netflix players the moment your eyes close.
  * **Workstation Lock:** Instantly locks your Windows computer workstation if you fully pass out to save energy and secure your environment.

---

## 🛠️ Built With
* **Python 3.14** (Core Engine)
* **CustomTkinter** (Premium UI/UX Design Framework)
* **OpenCV (`cv2`)** (Real-time Vision Processing & Image Analytics)
* **Haar Cascades** Tree-based tracking (`haarcascade_eye_tree_eyeglasses.xml`) for pinpoint open vs. closed eye classification.

---

## 🚀 Step-by-Step Installation

### 1. Clone or Open the Workspace
Make sure your project directory contains the following file structure:
```text
SLEEP_ALARM/
│
├── main.py
├── requirements.txt
└── Readme.md