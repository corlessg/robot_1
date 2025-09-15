# 🎤🤖 Voice-Controlled Robot Arm

This project is a **voice-controlled robotic arm** powered by a Raspberry Pi and an Arduino.  
The system listens for voice commands using **Whisper speech-to-text** and a **ReSpeaker mic array HAT** on the Pi, parses them into structured commands, and sends them over **Serial** to an Arduino running C++ firmware.  
The Arduino interprets those commands and controls servos to move the arm (starting with a simple "wave" gesture).

---

## 🚀 Features (Current & Planned)

### ✅ Current
- Whisper-based **speech recognition** on Raspberry Pi  
- Smart **microphone auto-selection** (prioritizes ReSpeaker HAT → Webcam mic → fallback device)  
- Regex-based **command parser** (`wave`, `move up/down`, `grip open/close`)  
- Serial interface between Python (RPi) and Arduino  
- Arduino firmware to interpret `"WAVE"` and move a servo back and forth  

### 🔜 Planned
- Natural language parsing for **specific joints and angles**  
- Additional servo motions: rotate, lift, grip  
- **Systemd auto-start** on Raspberry Pi so the system runs on boot  
- Configuration files to persist device selection and tuning parameters  
- Integration with ROS2 / Gazebo for simulation before deployment  

---

## 📂 Project Structure
robot_arm_project/
│── README.md # this file
│── firmware/ # Arduino firmware
│ ├── robot_arm_firmware.ino
│ ├── servo_manager.cpp
│ ├── servo_manager.h
│ └── commands.h
│
├── python/ # Python voice + control stack
│ ├── voice_arm/
│ │ ├── main.py # entry point (speech → parser → serial)
│ │ ├── speech/
│ │ │ ├── recognizer.py # Whisper + mic input
│ │ │ ├── parser.py # rule-based command parser
│ │ │ └── intent_schemas.py
│ │ ├── control/
│ │ │ ├── serial_interface.py # Arduino comms
│ │ │ └── command_builder.py
│ │ └── utils/ # configs, logging
│ └── tests/
│
├── docs/
│ ├── hardware_setup.md # wiring diagrams, servo pin mapping
│ ├── commands.md # command protocol spec
│ └── usage.md # running Python + Arduino together
│
└── simulation/ # (future) ROS2/Gazebo configs


