import cv2

print("Testing camera...")

camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)

success, frame = camera.read()

print("Camera opened:", success)

if success:
    cv2.imshow("Camera Test", frame)
    cv2.waitKey(3000)

camera.release()
cv2.destroyAllWindows()