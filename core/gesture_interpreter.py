from utils.landmark_utils import LandmarkUtils
from utils.motion_tracker import MotionTracker
from models.gesture_rules import GestureRules


class GestureInterpreter:
    def __init__(self):
        """
        Initializes gesture interpretation modules
        """
        self.landmark_utils = LandmarkUtils()
        self.motion_tracker = MotionTracker()
        self.gesture_rules = GestureRules()

    def interpret(self, hand_id, landmarks):
        """
        Interpret hand landmarks into gesture & motion
        :param hand_id: index of hand (0,1,...)
        :param landmarks: list of [id, x, y]
        :return: dictionary with interpreted data
        """
        if not landmarks:
            return {
                "fingers": [],
                "gesture": "NONE",
                "dx": 0,
                "dy": 0
            }

        # 1️⃣ Finger open / close
        fingers = self.landmark_utils.fingers_up(landmarks)

        # 2️⃣ Motion tracking
        dx, dy = self.motion_tracker.update(hand_id, landmarks)

        # 3️⃣ Gesture recognition
        gesture = self.gesture_rules.recognize(fingers)

        return {
            "fingers": fingers,
            "gesture": gesture,
            "dx": dx,
            "dy": dy
        }

    def reset_motion(self):
        """
        Reset motion tracking (on mode switch)
        """
        self.motion_tracker.reset()
