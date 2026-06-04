import cv2

# Open webcam
camera = cv2.VideoCapture(0)

# Check camera
if not camera.isOpened():
    print("Camera not found")
    exit()

while True:

    # Read frame
    success, frame = camera.read()

    if not success:
        print("Cannot read frame")
        break

    # Add text
    cv2.putText(frame,
                "Object Detection Running",
                (50, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2)

    # Show webcam
    cv2.imshow("Object Detection", frame)

    # ESC key to exit
    if cv2.waitKey(1) == 27:
        break

camera.release()
cv2.destroyAllWindows()