import cv2 as cv
import numpy as np

img = cv.imread('./images/cat.jpg')
cv.imshow('image', img)

# Translation
def translate(img, x, y):
    transMat = np.float32([[1,0,x],[0,1,y]])
    dimensions = (img.shape[1], img.shape[0])
    return cv.warpAffine(img, transMat, dimensions)

# -x --> Left
# -y --> Up
# x --> Right
# y --> Down

translated = translate(img, -300, -100)
cv.imshow('Translated', translated)

# Flipping
flip = cv.flip(img, -1)
cv.imshow('Flip', flip)


cv.waitKey(0)
cv.destroyAllWindows()