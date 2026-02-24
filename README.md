
# 🎨 InkMotion – Virtual Drawing using Hand Tracking

InkMotion is a real-time computer vision application that enables users to draw virtually in the air using hand gestures. The system tracks hand landmarks via webcam and allows dynamic drawing on a digital canvas.

---

## 🚀 Features

- ✋ Real-time hand tracking using MediaPipe
- 🖊️ Virtual drawing using index finger
- 🎨 Gesture-based color selection
- 🖥️ Live webcam + digital canvas overlay
- ⚡ Smooth and responsive drawing
- 🧠 Built using computer vision techniques

---

## 🛠️ Tech Stack

- Python 3.11
- OpenCV
- MediaPipe
- NumPy

---

## 📂 Project Structure

```

InkMotion/
│
├── draw.py
├── requirements.txt
└── README.md

````

---

## ⚙️ Installation Guide (Windows)

### 1️⃣ Install Python 3.11

Download from:
https://www.python.org/downloads/

Make sure to:
- ✔ Add Python to PATH
- ✔ Install pip

---

### 2️⃣ Create Virtual Environment

```powershell
python -m venv ink_env
ink_env\Scripts\activate
````

---

### 3️⃣ Install Dependencies

```powershell
pip install mediapipe==0.10.14 opencv-python numpy
```

---

### 4️⃣ Run the Application

```powershell
python draw.py
```

Press **Q** to exit.

---

## 🧠 How It Works

1. MediaPipe detects 21 hand landmarks in real-time.
2. The index finger tip coordinates are extracted.
3. Gesture recognition determines:

   * ✌ Selection Mode (Index + Middle finger up)
   * ☝ Drawing Mode (Only Index finger up)
4. OpenCV draws lines on a digital canvas.
5. The canvas is merged with the live webcam feed using bitwise operations.

---

## ✋ Gesture Controls

| Gesture                  | Action           |
| ------------------------ | ---------------- |
| Index finger up          | Draw             |
| Index + Middle finger up | Color selection  |
| Press Q                  | Exit application |

---

## 🧩 Challenges Faced

* Python version compatibility issues
* MediaPipe version conflicts
* Virtual environment setup debugging
* Real-time frame processing optimization

---

## 🎯 Learning Outcomes

* Understanding of HSV color space
* Landmark detection & coordinate mapping
* Real-time image processing
* Gesture-based interaction systems
* Environment and dependency management

---

## 📸 Future Enhancements

* Eraser gesture
* Brush thickness control
* Save drawing feature
* Shape detection using AI
* Multi-hand support
* Convert drawings to SVG

---

## 📌 Author

**Janhavi Patil**

Computer Vision & AI Enthusiast
Built as part of hands-on exploration in real-time gesture recognition.

---

## ⭐ If You Like This Project

Give it a star ⭐ and feel free to fork or improve it!

```
