<div align="center">

![Eye-Track Banner](docs/assets/banner.png)

# 👁️ Eye-Track: Hands-Free Computing Revolution
### Empowering Accessibility through Vision-Based Human-Computer Interaction

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python)](https://www.python.org/)
[![MediaPipe](https://img.shields.io/badge/MediaPipe-Latest-green?style=for-the-badge&logo=google)](https://mediapipe.dev/)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.x-orange?style=for-the-badge&logo=opencv)](https://opencv.org/)
[![License](https://img.shields.io/badge/License-MIT-red?style=for-the-badge)](LICENSE)

</div>

---

## 🌟 Overview
**Eye-Track** is a state-of-the-art assistive technology designed by the **IRIS** team. It eliminates the need for physical peripherals by translating human eye movements and facial gestures into precise system-level controls. Our mission is to bridge the digital divide for individuals with upper-limb disabilities, providing a seamless, software-driven, and cost-effective alternative to expensive hardware tracking systems.

---

## 🚀 Premium Features
- **✨ Precision Gaze Mapping**: Utilizes high-fidelity iris tracking to navigate the system cursor with sub-pixel accuracy.
- **⚡ Zero-Lag Interaction**: Optimized real-time processing using MediaPipe Face Mesh for fluid movements.
- **🖱️ Intelligent Gestures**: Integrated blink detection (EAR algorithm) for effortless mouse clicks.
- **💎 Glassmorphism UI**: Real-time visual feedback with a modern, high-tech aesthetic overlay.
- **🛡️ Privacy First**: Local processing ensures no video data ever leaves your device.

---

## 🛠️ System Architecture & Flow
The project follows a robust modular architecture to ensure high performance and reliability.

![Project Flow](docs/assets/flow_diagram.png)

### 1. Optical Input Capture
The system initializes the high-definition webcam feed, capturing frames at 30+ FPS to ensure responsive tracking.

### 2. AI-Driven Landmark Detection
Using Google’s **MediaPipe Face Mesh**, we identify 468+ facial landmarks. We specifically isolate the eye regions and iris contours with high precision.

### 3. Coordinate Transformation
Normalized eye coordinates are mapped to the native screen resolution using a sophisticated **Smoothing Algorithm** (Alpha-Smoothing) to eliminate jitter and micro-movements.

### 4. Semantic Action Triggering
- **Movement**: The cursor moves proportionally to the gaze direction.
- **Click**: A double-eye blink or sustained single-eye blink is detected via the **Eye Aspect Ratio (EAR)**, triggering a system-level click event through **PyAutoGUI**.

---

## 📸 Technical Proof of Concept
Our system has been validated across various lighting conditions and user profiles.

| **System Status** | **Live Mockup / Prototype** |
| :--- | :--- |
| **Active Tracking** | ![Result Mockup](docs/assets/result_mockup.png) |
| **Algorithm Performance** | High-fidelity landmark detection with < 20ms latency. |

---

## ⚙️ Quick Start

### Prerequisites
- **Python 3.8** (Recommended for maximum stability)
- **Standard HD Webcam**

### Installation & Execution
Simply clone the repository and run the automated launcher script:

```bash
# Clone the repository
git clone https://github.com/varshini-botla/EyeTrack-HandsFree.git

# Navigate to the project folder
cd EyeTrack-HandsFree

# Run the live application (Auto-configures environment)
run_app.bat
```

---

## 👥 Meet the IRIS Team
This project is the result of dedicated research and development by:
- **B. Varshini** (Lead Developer & Visionary)
- **P. Buchi Reddy** (Core Backend Architect)
- **P. Sai Siddha Gangadhar** (AI Research & Optimization)
- **K. Pooja** (UI/UX Engineering)

---

<div align="center">
  <p><i>"Technology is at its best when it brings people together and removes barriers."</i></p>
  <strong>© 2024-2025 IRIS Project | Aurora Higher Education and Research Academy</strong>
</div>
