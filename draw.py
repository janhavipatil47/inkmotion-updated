import cv2
import numpy as np
import mediapipe as mp

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

cap = cv2.VideoCapture(0)


canvas = None


colors = {
    "Blue": (255, 0, 0),
    "Green": (0, 255, 0),
    "Red": (0, 0, 255),
    "Yellow": (0, 255, 255)
}

current_color = colors["Blue"]
brush_thickness = 5
eraser_thickness = 50

xp, yp = 0, 0

def fingers_up(hand_landmarks):
    finger_tips = [8, 12, 16, 20]
    fingers = []

    if hand_landmarks.landmark[4].x < hand_landmarks.landmark[3].x:
        fingers.append(1)
    else:
        fingers.append(0)


    for tip in finger_tips:
        if hand_landmarks.landmark[tip].y < hand_landmarks.landmark[tip - 2].y:
            fingers.append(1)
        else:
            fingers.append(0)

    return fingers

while True:
    success, img = cap.read()
    if not success:
        break

    img = cv2.flip(img, 1)
    h, w, c = img.shape

    if canvas is None:
        canvas = np.zeros_like(img)

    rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_img)


    cv2.rectangle(img, (0, 0), (w, 80), (50, 50, 50), -1)

   
    x_pos = 50
    for name, color in colors.items():
        cv2.rectangle(img, (x_pos, 20), (x_pos + 80, 60), color, -1)
        cv2.putText(img, name, (x_pos + 5, 75),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        x_pos += 120

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:

            mp_draw.draw_landmarks(img, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            lm_list = []
            for id, lm in enumerate(hand_landmarks.landmark):
                cx, cy = int(lm.x * w), int(lm.y * h)
                lm_list.append((id, cx, cy))

            if lm_list:
                fingers = fingers_up(hand_landmarks)

                x1, y1 = lm_list[8][1], lm_list[8][2] 
                x2, y2 = lm_list[12][1], lm_list[12][2]  

                
                if fingers[1] and fingers[2]:
                    xp, yp = 0, 0

                    if y1 < 80:
                        if 50 < x1 < 130:
                            current_color = colors["Blue"]
                        elif 170 < x1 < 250:
                            current_color = colors["Green"]
                        elif 290 < x1 < 370:
                            current_color = colors["Red"]
                        elif 410 < x1 < 490:
                            current_color = colors["Yellow"]

                    cv2.rectangle(img, (x1, y1 - 20),
                                  (x2, y2 + 20), current_color, cv2.FILLED)

                
                if fingers[1] and not fingers[2]:
                    cv2.circle(img, (x1, y1), 10, current_color, cv2.FILLED)

                    if xp == 0 and yp == 0:
                        xp, yp = x1, y1

                    cv2.line(img, (xp, yp), (x1, y1),
                             current_color, brush_thickness)
                    cv2.line(canvas, (xp, yp), (x1, y1),
                             current_color, brush_thickness)

                    xp, yp = x1, y1

   
    gray_canvas = cv2.cvtColor(canvas, cv2.COLOR_BGR2GRAY)
    _, inv = cv2.threshold(gray_canvas, 50, 255, cv2.THRESH_BINARY_INV)
    inv = cv2.cvtColor(inv, cv2.COLOR_GRAY2BGR)

    img = cv2.bitwise_and(img, inv)
    img = cv2.bitwise_or(img, canvas)

    cv2.imshow("InkMotion - Virtual Drawing", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()