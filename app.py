import cv2

# -------------------------------
# 1. Load a pre-trained classifier
# -------------------------------
# OpenCV provides many Haar Cascade XML files for face, eyes, cars, etc.
# You can download more from: https://github.com/opencv/opencv/tree/master/data/haarcascades
# Example: face detection
cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
detector = cv2.CascadeClassifier(cascade_path)

# -------------------------------
# 2. Initialize video capture
# -------------------------------
# 0 = default camera (usually your laptop webcam)
# If you have multiple cameras, try 1, 2, etc.
cap = cv2.VideoCapture(0)

# Optional: set resolution
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 940)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 980)

print("Press 'q' to quit the video window.")

while True:
    # -------------------------------
    # 3. Read a frame from the camera
    # -------------------------------
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame")
        break

    # -------------------------------
    # 4. Convert to grayscale
    # -------------------------------
    # Haar cascades work better on grayscale images
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # -------------------------------
    # 5. Detect objects
    # -------------------------------
    # detectMultiScale returns rectangles around detected objects
    # Parameters:
    #   scaleFactor: how much image size is reduced at each scale
    #   minNeighbors: how many neighbors each rectangle should have to be kept
    objects = detector.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

    # -------------------------------
    # 6. Draw bounding boxes

    number =0
    # -------------------------------
    for (x, y, w, h) in objects:
        # Draw rectangle on the original frame
        # if a human face is detected, increment the number
        number += 1
        print("Human face detected:", number)
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        # Add label text
        cv2.putText(frame, f"Human face : {number}", (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

    # -------------------------------
    # 7. Display the frame
    # -------------------------------
    cv2.imshow("Camera - Object Detection", frame)

    # -------------------------------
    # 8. Exit condition
    # -------------------------------
    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# -------------------------------
# 9. Release resources
# -------------------------------
cap.release()
cv2.destroyAllWindows()