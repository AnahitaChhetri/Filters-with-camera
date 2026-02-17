import cv2
import numpy as np
def aply_filters(image, filter_type):
    img=image.copy()
    if filter_type=="red_tint":
        img[:,:,1]=img[:,:,0]=0
    elif filter_type=="green_tint":
        img[:,:,0]=img[:,:,2]=0
    elif filter_type=="blue_tint":
        img[:,:,1]=img[:,:,2]=0
    elif filter_type=="sobel":
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        sx=cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
        sy=cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
        sob=cv2.bitwise_or(sx.astype('uint8'), sy.astype('uint8'))
        img=cv2.cvtColor(sob,cv2.COLOR_BGR2GRAY)
    return image
def main():
    cam=cv2.VideoCapture(0)
    if not cam.isOpened():
        print("Cannot open camera")
        return
    ftype='original'
    print("Keys: 'r'=red tint, 'g'=green tint, 'b'=blue tint 's'=Sobel, 'q'=quit.")
    while True:
        ret,frame=cam.read()
        