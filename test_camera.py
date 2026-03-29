import cv2
from utils.camera import Camera

def main():
    cam = Camera(cam_index=0)

    while True:
        frame = cam.read_frame()
        if frame is None:
            break

        cv2.imshow("Live Camera Feed", frame)

        if cv2.waitKey(1) & 0xFF == 27:  # ESC key
            break

    cam.release()

if __name__ == "__main__":
    main()
