import time


class FPSCounter:
    def __init__(self):
        self.prev_time = time.time()
        self.fps = 0

    def update(self):
        """
        Calculate FPS using time difference between frames
        """
        current_time = time.time()
        diff = current_time - self.prev_time

        if diff > 0:
            self.fps = int(1 / diff)

        self.prev_time = current_time
        return self.fps
