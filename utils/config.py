# ==========================================================
# CAMERA CONFIGURATION
# ==========================================================
CAMERA_INDEX = 0
FRAME_WIDTH = 640
FRAME_HEIGHT = 480


# ==========================================================
# MEDIAPIPE HAND DETECTION CONFIG
# ==========================================================
STATIC_MODE = False
MAX_HANDS = 2
DETECTION_CONFIDENCE = 0.7
TRACKING_CONFIDENCE = 0.6


# ==========================================================
# HAND LANDMARK INDICES (MediaPipe)
# ==========================================================
WRIST = 0

THUMB_TIP = 4
THUMB_PIP = 2

INDEX_TIP = 8
INDEX_PIP = 6

MIDDLE_TIP = 12
MIDDLE_PIP = 10

RING_TIP = 16
RING_PIP = 14

PINKY_TIP = 20
PINKY_PIP = 18


# ==========================================================
# GESTURE THRESHOLDS
# ==========================================================
PINCH_DISTANCE_THRESHOLD = 40        # For click & volume control

HELLO_MOTION_THRESHOLD_X = 20        # Horizontal motion for "HELLO"
HELLO_MOTION_THRESHOLD_Y = 15


# ==========================================================
# VIRTUAL MOUSE SETTINGS
# ==========================================================
MOUSE_SMOOTHENING = 7
ENABLE_MOUSE_CLICK = True


# ==========================================================
# VOLUME CONTROL SETTINGS
# ==========================================================
VOLUME_MIN_DISTANCE = 30
VOLUME_MAX_DISTANCE = 200
VOLUME_SMOOTH_THRESHOLD = 1          # Prevent volume jitter


# ==========================================================
# DRAWING BOARD SETTINGS
# ==========================================================
BRUSH_THICKNESS = 5
DRAW_COLOR = (0, 255, 0)             # Green


# ==========================================================
# APP CONTROL SETTINGS
# ==========================================================
ACTION_COOLDOWN = 0.7                # Seconds between actions


# ==========================================================
# FPS SETTINGS
# ==========================================================
FPS_TEXT_POSITION = (20, 40)
FPS_FONT_SCALE = 0.8
FPS_COLOR = (0, 255, 0)


# ==========================================================
# UI / OVERLAY SETTINGS
# ==========================================================
OVERLAY_BG_COLOR = (0, 0, 0)
OVERLAY_TEXT_COLOR = (255, 255, 255)


# ==========================================================
# SYSTEM MODES
# ==========================================================
MODES = [
    "ANALYSIS",
    "MOUSE",
    "VOLUME",
    "DRAW",
    "APP",
    "SIGN"
]


# ==========================================================
# KEYBOARD CONTROLS
# ==========================================================
KEY_NEXT_MODE = ord('n')
KEY_CLEAR_DRAWING = ord('c')
KEY_EXIT = 27        # ESC key


# ==========================================================
# DEBUG FLAGS (OPTIONAL)
# ==========================================================
SHOW_LANDMARKS = True
SHOW_HANDEDNESS = True
SHOW_DEBUG_TEXT = False
