✋ Hand Gesture Controlled App Launcher

Control your PC using hand gestures detected from a webcam!
This project uses Python, OpenCV, and Mediapipe to recognize gestures and launch apps like Chrome, VS Code, LinkedIn, and Terminal.

🚀 Features:-
🖐️ Gesture Recognition using Mediapipe
🎯 Strict Mapping (only assigned gesture triggers app)
🌐 Open Chrome → LinkedIn
💻 Launch VS Code
📟 Open Terminal

🛠️ Tech Stack:-
Python
OpenCV
Mediapipe
Numpy
OS

▶️Usage:-
Clone this repo

Install requirements:-
pip install opencv-python mediapipe numpy

Run the script:
python gesture_control.py

Show gestures to open apps!

📸 Demo:-
in video


🔹 Project Explanation: Hand Gesture Controlled App Launcher:-
This Python project uses OpenCV and MediaPipe to detect hand gestures in real-time through a webcam and map them to specific PC actions.
How it works:

Hand Detection:
MediaPipe Hands model detects 21 hand landmarks from the live webcam feed.
OpenCV is used to capture and display the video frames.

Finger Counting Logic:
A custom function count_fingers() analyzes landmark positions to check which fingers are up/down.
For example, if only the index finger is raised → it is recognized as [0,1,0,0,0].

Strict Gesture Mapping:
Each gesture corresponds to one specific action:
👉 Index Finger Only → Opens LinkedIn in Chrome
✌ Index + Middle → Opens Chrome browser
🤟 Index + Middle + Ring → Opens VS Code
✊ Fist (all down) → Opens Terminal (CMD)

Cooldown System:
To avoid multiple triggers, a 3-second cooldown (cooldown = 3) ensures one action is executed at a time.

Visualization:
Landmarks are drawn on the hand in real-time for user feedback.

⚡ Tech Stack:
Python
OpenCV
MediaPipe
OS, Time libraries

📌 Use Case: A fun and interactive way to control your PC with hand gestures – useful for automation, accessibility, or experimenting with computer vision.

