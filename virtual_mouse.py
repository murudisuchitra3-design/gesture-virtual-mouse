import cv2
import mediapipe as mp
import pyautogui
import math
import time
import os
import warnings

# ---------------- CLEAN OUTPUT ----------------
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'
warnings.filterwarnings("ignore")

# ---------------- CAMERA ----------------
cap = cv2.VideoCapture(0)

# ---------------- MEDIAPIPE ----------------
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.75)
mp_draw = mp.solutions.drawing_utils

screen_w, screen_h = pyautogui.size()

# ---------------- VARIABLES ----------------
prev_x, prev_y = 0, 0
prev_iy = 0
last_action_time = 0

smoothening = 10  # higher = smoother, more stable

# ---------------- DISTANCE ----------------
def dist(a, b):
    return math.sqrt((a[0]-b[0])**2 + (a[1]-b[1])**2)

# ---------------- MAIN LOOP ----------------
while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)
    h, w, c = frame.shape

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        hand = result.multi_hand_landmarks[0]
        lm = hand.landmark

        # ---------------- FINGERS ----------------
        ix, iy = int(lm[8].x * w), int(lm[8].y * h)
        tx, ty = int(lm[4].x * w), int(lm[4].y * h)
        mx, my = int(lm[12].x * w), int(lm[12].y * h)

        # ---------------- CURSOR (STABLE) ----------------
        target_x = screen_w * lm[8].x
        target_y = screen_h * lm[8].y

        curr_x = prev_x + (target_x - prev_x) / smoothening
        curr_y = prev_y + (target_y - prev_y) / smoothening

        pyautogui.moveTo(curr_x, curr_y)

        prev_x, prev_y = curr_x, curr_y

        # =====================================================
        # ✌️ SCROLL MODE (ONLY WHEN INDEX + MIDDLE TOGETHER)
        # =====================================================
        scroll_mode = dist((ix, iy), (mx, my)) < 45

        if scroll_mode:
            if prev_iy != 0:
                move = iy - prev_iy

                if abs(move) > 5:  # ignore small noise
                    pyautogui.scroll(-move * 2)  # stronger scroll

            prev_iy = iy

        else:
            prev_iy = 0

            # =================================================
            # 👆 LEFT CLICK (THUMB + INDEX)
            # =================================================
            if dist((ix, iy), (tx, ty)) < 35:
                if time.time() - last_action_time > 0.5:
                    pyautogui.click()
                    last_action_time = time.time()

            # =================================================
            # ✌️ RIGHT CLICK (THUMB + MIDDLE)
            # =================================================
            if dist((tx, ty), (mx, my)) < 35:
                if time.time() - last_action_time > 0.5:
                    pyautogui.rightClick()
                    last_action_time = time.time()

        # ---------------- DRAW ----------------
        mp_draw.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)

    cv2.putText(frame, "SMART MOUSE PRO", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)

    cv2.imshow("Virtual Mouse", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()