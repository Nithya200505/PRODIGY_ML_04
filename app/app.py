import cv2
import numpy as np
from tensorflow.keras.models import load_model

print("Loading model...")

# Load model
model = load_model("../model/gesture_model.keras")

print("Model loaded successfully!")

# Gesture labels
gesture_names = [
    "Palm",
    "L",
    "Fist",
    "Fist Moved",
    "Thumb",
    "Index",
    "OK",
    "Palm Moved",
    "C",
    "Down"
]

# Open webcam
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

while True:

    ret, frame = cap.read()

    if not ret:
        print("Cannot access webcam")
        break

    # Define hand region
    x1, y1 = 100, 100
    x2, y2 = 300, 300

    # Draw rectangle
    cv2.rectangle(frame, (x1, y1), (x2, y2), (0,255,0), 2)

    # Crop hand region
    roi = frame[y1:y2, x1:x2]

    # Resize ROI
    img = cv2.resize(roi, (64,64))

    # Normalize
    img = img / 255.0

    # Expand dimensions
    img = np.expand_dims(img, axis=0)

    # Predict gesture
    prediction = model.predict(img, verbose=0)

    class_index = np.argmax(prediction)

    gesture = gesture_names[class_index]

    # Display gesture
    cv2.putText(
        frame,
        f'Gesture: {gesture}',
        (20, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0,255,0),
        2
    )

    # Show webcam
    cv2.imshow("Hand Gesture Recognition", frame)

    # Press q to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()