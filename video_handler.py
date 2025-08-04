import cv2
import numpy as np

video_path = "./video/vidFile.mp4"
output_path = "./outputs/output.avi"

class VideoHandler:
    def __init__(self):
        '''Initial video and video saving properties'''
        self.cap = cv2.VideoCapture(0)

        width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

        self.fps = self.cap.get(cv2.CAP_PROP_FPS)
        if self.fps == 0:
            self.fps = 25

        fourcc = cv2.VideoWriter_fourcc(*'MJPG')
        self.writer = cv2.VideoWriter(output_path, fourcc, self.fps, (width, height))



    def video_read(self):
        '''Read the video'''
        return self.cap.read()
    
    def video_show(self, frames):
        '''Show the process video'''
        cv2.imshow("Smart Color Picker", frames)
        return cv2.waitKey(5) & 0xFF == ord('q')
    
    def video_write(self, frames):
        '''Video saving'''
        if self.writer:
            self.writer.write(frames)

    def release(self):
        '''Release video and destroy the windows'''
        self.cap.release()
        if self.writer:
            self.writer.release()

        cv2.destroyAllWindows()