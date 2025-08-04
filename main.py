import cv2
import numpy as np
from video_handler import VideoHandler
import processing


def main():
    '''Maintain the full process'''
    video = VideoHandler()

    while True:
        ret, frames = video.video_read()

        if not ret:
            print("Load video")
            break
        else:
            frames = processing.frame_processing(frames)
            video.video_write(frames)
            close = video.video_show(frames)

            if close:
                break
        
    video.release()




if __name__ == "__main__":
    main()