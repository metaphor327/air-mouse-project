import cv2
import mediapipe as mp
import pyautogui
import numpy as np
import math
import time

# ===== 초기 설정 =====
mp_hands = mp.solutions.hands

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

mp_drawing = mp.solutions.drawing_utils

SCREEN_WIDTH, SCREEN_HEIGHT = pyautogui.size()

pyautogui.PAUSE = 0
pyautogui.FAILSAFE = False
pyautogui.MINIMUM_DURATION = 0

# ===== 카메라 설정 =====
CAM_WIDTH, CAM_HEIGHT = 1280, 720

cap = cv2.VideoCapture(0)

cap.set(cv2.CAP_PROP_FRAME_WIDTH, CAM_WIDTH)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, CAM_HEIGHT)

# ===== ROI =====
ROI_WIDTH = 480
ROI_HEIGHT = 320

ROI_X1 = (CAM_WIDTH - ROI_WIDTH) // 2
ROI_Y1 = (CAM_HEIGHT - ROI_HEIGHT) // 2 + 50

ROI_X2 = ROI_X1 + ROI_WIDTH
ROI_Y2 = ROI_Y1 + ROI_HEIGHT

# ===== 설정 =====
SMOOTHENING = 5

EXIT_HOLD_FRAMES = 15

SCROLL_SENSITIVITY = 0.12

PINCH_ON = 0.45
PINCH_OFF = 0.75

CLICK_DELAY = 0.2

# ===== 상태 변수 =====
plocX, plocY = 0, 0
clocX, clocY = 0, 0

first_move = True

exit_counter = 0

prev_time = 0

prev_scroll_y = 0

last_click_time = 0

index_armed = False
middle_armed = False
ring_armed = False


# ===== 함수 =====
def fingers_up(lm):

    fingers = [1 if lm[4].x < lm[3].x else 0]

    tips = [8, 12, 16, 20]
    pips = [6, 10, 14, 18]

    for tip, pip in zip(tips, pips):
        fingers.append(1 if lm[tip].y < lm[pip].y else 0)

    return fingers


def hand_size(lm, w, h):

    x0, y0 = lm[0].x * w, lm[0].y * h
    x9, y9 = lm[9].x * w, lm[9].y * h

    return math.hypot(x9 - x0, y9 - y0)


def rel_distance(p1, p2, w, h, hsize):

    d = math.hypot(
        (p1.x - p2.x) * w,
        (p1.y - p2.y) * h
    )

    return d / hsize if hsize > 0 else 999


print("=" * 50)
print("        AIR MOUSE")
print("=" * 50)
print(" 이동       : 손바닥 이동")
print(" 좌클릭     : 엄지 + 검지")
print(" 더블클릭   : 엄지 + 중지")
print(" 우클릭     : 엄지 + 약지")
print(" 스크롤     : 엄지 + 새끼")
print(" 종료       : 새끼손가락만 펴기")
print("=" * 50)

# ===== 메인 루프 =====
while cap.isOpened():

    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)

    h, w, _ = frame.shape

    img_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = hands.process(img_rgb)

    cv2.rectangle(
        frame,
        (ROI_X1, ROI_Y1),
        (ROI_X2, ROI_Y2),
        (255, 0, 255),
        2
    )

    mode_text = "Waiting..."
    mode_color = (200, 200, 200)

    if results.multi_hand_landmarks:

        for hand_landmarks in results.multi_hand_landmarks:

            mp_drawing.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            lm = hand_landmarks.landmark

            f = fingers_up(lm)

            # ===== 종료 =====
            if f == [0, 0, 0, 0, 1]:

                exit_counter += 1

                cv2.putText(
                    frame,
                    f"EXIT in {EXIT_HOLD_FRAMES - exit_counter}",
                    (50, 100),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1.2,
                    (0, 0, 255),
                    3
                )

                if exit_counter >= EXIT_HOLD_FRAMES:
                    cap.release()
                    cv2.destroyAllWindows()
                    exit()

            else:
                exit_counter = 0

            # ===== 좌표 =====
            tx, ty = int(lm[4].x * w), int(lm[4].y * h)

            px, py = int(lm[9].x * w), int(lm[9].y * h)

            ix, iy = int(lm[8].x * w), int(lm[8].y * h)

            mx, my = int(lm[12].x * w), int(lm[12].y * h)

            rx, ry = int(lm[16].x * w), int(lm[16].y * h)

            pinky_x, pinky_y = int(lm[20].x * w), int(lm[20].y * h)

            # ===== 거리 계산 =====
            hsize = hand_size(lm, w, h)

            d_index = rel_distance(
                lm[4], lm[8], w, h, hsize
            )

            d_middle = rel_distance(
                lm[4], lm[12], w, h, hsize
            )

            d_ring = rel_distance(
                lm[4], lm[16], w, h, hsize
            )

            d_pinky = rel_distance(
                lm[4], lm[20], w, h, hsize
            )

            # =================================================
            # 손바닥 이동
            # =================================================
            fx = np.interp(
                px,
                [ROI_X1, ROI_X2],
                [0, SCREEN_WIDTH]
            )

            fy = np.interp(
                py,
                [ROI_Y1, ROI_Y2],
                [0, SCREEN_HEIGHT]
            )

            if first_move:
                plocX, plocY = fx, fy
                first_move = False

            clocX = plocX + (fx - plocX) / SMOOTHENING
            clocY = plocY + (fy - plocY) / SMOOTHENING

            pyautogui.moveTo(clocX, clocY)

            plocX, plocY = clocX, clocY

            mode_text = "MOVE"
            mode_color = (0, 255, 255)

            # =================================================
            # 스크롤 (엄지 + 새끼)
            # =================================================
            if d_pinky < PINCH_ON:

                mode_text = "SCROLL"
                mode_color = (255, 0, 255)

                current_scroll_y = py

                if prev_scroll_y != 0:

                    scroll_diff = (
                        prev_scroll_y - current_scroll_y
                    )

                    if abs(scroll_diff) > 2:

                        pyautogui.scroll(
                            int(
                                scroll_diff *
                                SCROLL_SENSITIVITY *
                                80
                            )
                        )

                prev_scroll_y = current_scroll_y

            else:
                prev_scroll_y = 0

            # =================================================
            # 클릭 준비
            # =================================================
            if f[1] == 1 and d_index > PINCH_OFF:
                index_armed = True

            if f[2] == 1 and d_middle > PINCH_OFF:
                middle_armed = True

            if f[3] == 1 and d_ring > PINCH_OFF:
                ring_armed = True

            # =================================================
            # 좌클릭
            # =================================================
            if (
                index_armed and
                d_index < PINCH_ON and
                time.time() - last_click_time > CLICK_DELAY
            ):

                pyautogui.click()

                last_click_time = time.time()

                mode_text = "CLICK!"
                mode_color = (255, 255, 0)

                index_armed = False

            # =================================================
            # 더블클릭
            # =================================================
            elif (
                middle_armed and
                d_middle < PINCH_ON and
                time.time() - last_click_time > CLICK_DELAY
            ):

                pyautogui.doubleClick()

                last_click_time = time.time()

                mode_text = "DOUBLE!"
                mode_color = (0, 255, 0)

                middle_armed = False

            # =================================================
            # 우클릭
            # =================================================
            elif (
                ring_armed and
                d_ring < PINCH_ON and
                time.time() - last_click_time > CLICK_DELAY
            ):

                pyautogui.rightClick()

                last_click_time = time.time()

                mode_text = "RIGHT CLICK!"
                mode_color = (0, 165, 255)

                ring_armed = False

            # ===== 시각화 =====
            cv2.circle(frame, (px, py), 10, (0, 255, 255), -1)

            if f[1]:
                cv2.line(
                    frame,
                    (tx, ty),
                    (ix, iy),
                    (255, 255, 255),
                    2
                )

            if f[2]:
                cv2.line(
                    frame,
                    (tx, ty),
                    (mx, my),
                    (200, 200, 255),
                    2
                )

            if f[3]:
                cv2.line(
                    frame,
                    (tx, ty),
                    (rx, ry),
                    (150, 150, 255),
                    2
                )

            if d_pinky < PINCH_ON:
                cv2.line(
                    frame,
                    (tx, ty),
                    (pinky_x, pinky_y),
                    (255, 0, 255),
                    3
                )

    # ===== FPS =====
    cur_time = time.time()

    fps = 1 / (cur_time - prev_time) if prev_time else 0

    prev_time = cur_time

    cv2.rectangle(
        frame,
        (0, 0),
        (w, 45),
        (0, 0, 0),
        cv2.FILLED
    )

    cv2.putText(
        frame,
        f"Mode: {mode_text}",
        (10, 32),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        mode_color,
        2
    )

    cv2.putText(
        frame,
        f"FPS: {int(fps)}",
        (w - 130, 32),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 255, 255),
        2
    )

    cv2.imshow("Air Mouse Ultimate", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()

cv2.destroyAllWindows()