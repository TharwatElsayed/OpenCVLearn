import cv2 as cv
# Reading videos
capture = cv.VideoCapture('./videos/v1.mp4')

while True:
    isTrue, frame = capture.read()
    if isTrue:
        cv.imshow('Video', frame)
        if cv.waitKey(20) & 0xFF == ord('x'):
            break
    else:
        break

capture.release()
cv.destroyAllWindows()