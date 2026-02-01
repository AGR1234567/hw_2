import cv2
import os
import numpy as np

img=cv2.imread('C:/Users/shuvo/OneDrive/Documents/Aurin - Home/Python classes/practice/Open CV/images/car.jpg', cv2.IMREAD_COLOR)
cv2.imshow('Car', img)
cv2.waitKey(0)

img_resized=cv2.resize(img, (600,400))
cv2.imshow('Car Resized', img_resized)
cv2.waitKey(0)

kernel3=np.ones((3,3), np.uint8)
eroded=cv2.erode(img_resized, kernel3)
cv2.imshow('Eroded Car3', eroded)
cv2.waitKey(0)

kernel5=np.ones((5,5), np.uint8)
eroded=cv2.erode(img_resized, kernel5)
cv2.imshow('Eroded Car5', eroded)
cv2.waitKey(0)

kernel7=np.ones((7,7), np.uint8)
eroded=cv2.erode(img_resized, kernel7)
cv2.imshow('Eroded Car7', eroded)
cv2.waitKey(0)