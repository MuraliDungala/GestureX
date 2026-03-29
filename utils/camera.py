import cv2

class Camera:
    def __init__(self, cam_index=0, width=640, height=480):
        self.cap = cv2.VideoCapture(cam_index, cv2.CAP_DSHOW)

        if not self.cap.isOpened():
            raise IOError("❌ Cannot open webcam")

        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)

    def read_frame(self):
        success, frame = self.cap.read()
        if not success:
            print("⚠️ Failed to read frame")
            return None
        return frame

    def release(self):
        self.cap.release()
        cv2.destroyAllWindows()
