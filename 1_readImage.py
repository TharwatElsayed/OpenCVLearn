import cv2 as cv

img = cv.imread('./images/orangeTree.jpg')

cv.imshow('Image', img)

cv.waitKey(0)

cv.destroyAllWindows()
print("Image read successfully")