import cv2
import mediapipe as mp
import numpy as np
import threading
import time
import pygame

# ---------------- SETUP ---------------- #

pygame.mixer.init()

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

# string positions (closer like real guitar)
strings_y = [180, 210, 240, 270, 300, 330]

# sound files
sounds = [
    "assets/s1.mp3",
    "assets/s2.mp3",
    "assets/s3.mp3",
    "assets/s4.mp3",
    "assets/s5.mp3",
    "assets/s6.mp3"
]

# load sounds
sound_objects = []
for s in sounds:
    try:
        sound_objects.append(pygame.mixer.Sound(s))
    except:
        sound_objects.append(None)

# cooldown
last_played = [0] * 6
COOLDOWN = 0.2

# finger tips
finger_tips = [8]

prev_positions = {}

# ---------------- FUNCTIONS ---------------- #

def play_sound(sound_obj):
    if sound_obj:
        threading.Thread(target=sound_obj.play, daemon=True).start()


def get_slanted_string_points(y, w, h):
    left_x = 80
    left_y = int(y - 40)

    right_x = w - 80
    right_y = int(y + 40)

    return (left_x, left_y), (right_x, right_y)


def distance_to_line(px, py, x1, y1, x2, y2):
    line_len_sq = (x2 - x1)**2 + (y2 - y1)**2

    if line_len_sq == 0:
        return np.sqrt((px - x1)**2 + (py - y1)**2)

    t = max(0, min(1, ((px - x1)*(x2-x1) + (py-y1)*(y2-y1)) / line_len_sq))

    cx = x1 + t * (x2 - x1)
    cy = y1 + t * (y2 - y1)

    return np.sqrt((px - cx)**2 + (py - cy)**2)


# ---------------- MAIN LOOP ---------------- #

while True:
    success, img = cap.read()
    if not success:
        break

    img = cv2.flip(img, 1)
    h, w, _ = img.shape

    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(imgRGB)

    # draw strings
    for i, y in enumerate(strings_y):
        start, end = get_slanted_string_points(y, w, h)

        cv2.line(img, start, end, (0, 255, 0), 4)

        cv2.putText(img, str(i+1), (end[0]+5, end[1]),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,255,0), 2)

    # hand tracking
    if results.multi_hand_landmarks:
        for handLms in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(img, handLms, mp_hands.HAND_CONNECTIONS)

            for tip in finger_tips:
                x = int(handLms.landmark[tip].x * w)
                y = int(handLms.landmark[tip].y * h)

                cv2.circle(img, (x, y), 8, (255, 0, 0), -1)

                # tail effect
                if tip in prev_positions:
                    px, py = prev_positions[tip]
                    cv2.line(img, (px, py), (x, y), (255,255,255), 2)

                prev_positions[tip] = (x, y)

                # check collision
                for i, sy in enumerate(strings_y):
                    start, end = get_slanted_string_points(sy, w, h)

                    dist = distance_to_line(x, y, start[0], start[1], end[0], end[1])

                    if dist < 25:
                        now = time.time()

                        if now - last_played[i] > COOLDOWN:
                            play_sound(sound_objects[i])
                            last_played[i] = now
                            print(f"🎸 String {i+1}")

    cv2.putText(img, "Virtual Guitar - Move fingers across strings",
                (10,30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255,255,255), 2)

    cv2.putText(img, "Press Q or ESC to exit",
                (10,60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255,255,255), 2)

    cv2.imshow("Virtual Guitar", img)

    key = cv2.waitKey(1)
    if key == 27 or key == ord('q'):
        break

# cleanup
cap.release()
cv2.destroyAllWindows()
pygame.mixer.quit()

print("🎸 Guitar closed")