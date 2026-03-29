import math
import pyautogui


class VolumeControl:
    def __init__(self):
        """
        Initialize system volume controller using keyboard volume keys
        This is the most reliable method on Windows
        """
        self.prev_distance = 0
        self.volume_cmd_count = 0
        self.debounce_threshold = 5  # Pixels threshold before sending command
        print("[VOLUME] Using keyboard volume control (Volume Up/Down keys) ✓")

    def set_volume_by_distance(self, landmarks, min_dist=15, max_dist=100):
        """
        Control volume using distance between thumb & index finger
        Uses Windows keyboard volume keys (Volume Up/Down)
        
        :param landmarks: list of [id, x, y] for each hand joint
        :param min_dist: minimum distance (fingers close = lower volume)
        :param max_dist: maximum distance (fingers spread = higher volume)
        """
        if not landmarks or len(landmarks) < 9:
            return

        try:
            # Thumb tip (landmark 4) & Index finger tip (landmark 8)
            thumb_x, thumb_y = landmarks[4][1], landmarks[4][2]
            index_x, index_y = landmarks[8][1], landmarks[8][2]

            # Calculate Euclidean distance between thumb and index finger
            current_distance = math.hypot(index_x - thumb_x, index_y - thumb_y)

            # Only process if distance has changed significantly (debounce)
            distance_change = abs(current_distance - self.prev_distance)
            
            if distance_change > self.debounce_threshold:
                # Determine if volume should go up (fingers farther) or down (fingers closer)
                if current_distance > self.prev_distance:
                    # Distance increased = Volume UP
                    pyautogui.press('volumeup')
                    self.volume_cmd_count += 1
                    print(f"[VOLUME] UP   Distance: {current_distance:.0f}px")
                elif current_distance < self.prev_distance:
                    # Distance decreased = Volume DOWN
                    pyautogui.press('volumedown')
                    self.volume_cmd_count += 1
                    print(f"[VOLUME] DOWN Distance: {current_distance:.0f}px")
                
                self.prev_distance = current_distance

        except Exception as e:
            # Silently handle errors - volume control is optional
            pass
