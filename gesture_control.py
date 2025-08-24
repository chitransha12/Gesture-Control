import cv2
import mediapipe as mp
import os
import time

# Mediapipe setup
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
hands = mp_hands.Hands(min_detection_confidence=0.8, min_tracking_confidence=0.8)

cap = cv2.VideoCapture(0)

last_action_time = 0
cooldown = 3   # seconds ka delay

def count_fingers(hand_landmarks):
    fingers_up = []

    # Thumb (alag axis hota hai isliye alag check karte hai)
    if hand_landmarks.landmark[4].x < hand_landmarks.landmark[3].x:
        fingers_up.append(1)  # thumb up
    else:
        fingers_up.append(0)

    # Index, Middle, Ring, Pinky
    finger_tips = [8, 12, 16, 20]
    for tip in finger_tips:
        if hand_landmarks.landmark[tip].y < hand_landmarks.landmark[tip - 2].y:
            fingers_up.append(1)
        else:
            fingers_up.append(0)

    return fingers_up  # list of 5 (thumb → pinky)


while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb_frame)

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            fingers = count_fingers(hand_landmarks)
            current_time = time.time()

            if current_time - last_action_time > cooldown:
                # 🎯 Strict mapping
                if fingers == [0,1,0,0,0]:   # Sirf index finger
                    print("👉 Opening LinkedIn...")
                    os.system("start chrome https://www.linkedin.com")
                    last_action_time = current_time

                elif fingers == [0,1,1,0,0]: # Index + Middle
                    print("✌ Opening Chrome...")
                    os.system("start chrome")
                    last_action_time = current_time

                elif fingers == [0,1,1,1,0]: # Index + Middle + Ring
                    print("🤟 Opening VS Code...")
                    os.system("code")
                    last_action_time = current_time

                elif fingers == [0,0,0,0,0]: # Closed fist
                    print("✊ Opening Terminal...")
                    os.system("start cmd")
                    last_action_time = current_time

    cv2.imshow("Hand Gesture Control (Strict)", frame)

    if cv2.waitKey(1) & 0xFF == 27:  # ESC to exit
        break

cap.release()
cv2.destroyAllWindows()
