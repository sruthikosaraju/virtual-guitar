# Virtual-Guiter

A small computer-vision music project where your hand acts like a guitar pick.
The app tracks your finger using webcam input and plays string sounds when your finger crosses virtual strings on screen.

## About This Project
This project was made during my coding practice time.
I built the core logic myself, and whenever I got stuck in some code areas (like hand tracking flow, string collision checks, or sound trigger handling), I used AI help to move forward and understand the solution better.

## Features
- Real-time hand tracking with MediaPipe
- 6 virtual guitar strings on the camera frame
- MP3 sound playback for each string
- Simple cooldown to avoid repeated rapid triggering
- Press Q or ESC to exit

## Tech Used
- Python
- OpenCV
- MediaPipe
- Pygame
- NumPy

## Run Locally
1. Create and activate a virtual environment
2. Install dependencies:
   pip install opencv-python mediapipe pygame numpy
3. Run the app:
   python main.py

## Notes
- Keep your hand visible and move your index finger across the strings.
- Make sure audio is enabled on your system.
