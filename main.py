import cv2
import pyautogui

# ==================================================
# Utils
# ==================================================
from utils.camera import Camera
from utils.fps_counter import FPSCounter
from utils.landmark_utils import LandmarkUtils
from utils.motion_tracker import MotionTracker
from utils.config import (
    CAMERA_INDEX, FRAME_WIDTH, FRAME_HEIGHT,
    KEY_NEXT_MODE, KEY_CLEAR_DRAWING, KEY_EXIT
)

# ==================================================
# Core
# ==================================================
from core.hand_detector import HandDetector
from core.hand_tracker import HandTracker
from core.mode_manager import ModeManager

# ==================================================
# Models
# ==================================================
from models.gesture_rules import GestureRules

# ==================================================
# Applications
# ==================================================
from applications.virtual_mouse import VirtualMouse
from applications.volume_control import VolumeControl
from applications.drawing_board import DrawingBoard
from applications.app_control import AppControl
from applications.sign_language import SignLanguageRecognizer

# ==================================================
# UI
# ==================================================
from ui.overlay import Overlay
from ui.hud import HUD


def main():
    # -----------------------
    # Initialization
    # -----------------------
    camera = Camera(CAMERA_INDEX, FRAME_WIDTH, FRAME_HEIGHT)
    detector = HandDetector()
    tracker = HandTracker()

    landmark_utils = LandmarkUtils()
    motion_tracker = MotionTracker()
    gesture_rules = GestureRules()
    mode_manager = ModeManager()
    fps_counter = FPSCounter()

    overlay = Overlay()
    hud = HUD()

    screen_w, screen_h = pyautogui.size()
    mouse = VirtualMouse(screen_w, screen_h)
    try:
        volume = VolumeControl()
    except Exception as e:
        print(f"Warning: Volume control initialization failed: {e}")
        volume = None
    drawing_app = AppControl()
    sign_recognizer = SignLanguageRecognizer()

    # Initialize drawing board after first frame
    frame = camera.read_frame()
    h, w, _ = frame.shape
    drawing_board = DrawingBoard(w, h)

    # -----------------------
    # Main Control Loop
    # -----------------------
    while True:
        frame = camera.read_frame()
        if frame is None:
            break

        # 1️⃣ Hand Detection
        frame, results = detector.detect_hands(frame, draw=True)

        # 2️⃣ Hand Tracking
        hands = tracker.update(frame, results)
        hand_count = tracker.get_hand_count()

        # 3️⃣ FPS
        fps = fps_counter.update()

        gesture = "NONE"
        dx = dy = 0

        # 4️⃣ Process ONLY first hand for control
        if hand_count > 0:
            landmarks = tracker.get_hand_landmarks(0)

            # Finger state detection
            fingers = landmark_utils.fingers_up(landmarks)

            # Gesture recognition (DIRECT via GestureRules)
            gesture = gesture_rules.recognize(fingers)

            # Motion tracking
            dx, dy = motion_tracker.update(0, landmarks)

            # 5️⃣ Mode-based execution
            mode = mode_manager.get_mode()

            if mode == "MOUSE":
                mouse.move_cursor(landmarks, w, h)
                mouse.click_if_pinch(landmarks)

            elif mode == "VOLUME":
                if volume:
                    volume.set_volume_by_distance(landmarks)

            elif mode == "DRAW":
                drawing_board.draw(landmarks)

            elif mode == "APP":
                drawing_app.execute(gesture)

            elif mode == "SIGN":
                gesture = sign_recognizer.recognize(fingers, dx, dy)

        # 6️⃣ Overlay drawing canvas (DRAW mode)
        if mode_manager.is_mode("DRAW"):
            frame = drawing_board.overlay(frame)

        # 7️⃣ On-Screen UI
        frame = overlay.draw(
            frame,
            fps=fps,
            gesture=gesture,
            mode=mode_manager.get_mode(),
            hand_count=hand_count
        )

        frame = hud.draw_mode(frame, mode_manager.get_mode())
        frame = hud.draw_controls(frame)
        frame = hud.draw_status(frame, active=True)

        cv2.imshow("Unified Hand Gesture Interaction System", frame)

        # -----------------------
        # Keyboard Controls
        # -----------------------
        key = cv2.waitKey(1) & 0xFF

        if key == KEY_NEXT_MODE:
            mode_manager.next_mode()
            motion_tracker.reset()

        elif key == KEY_CLEAR_DRAWING:
            drawing_board.clear()

        elif key == KEY_EXIT:
            break

    camera.release()


if __name__ == "__main__":
    main()
