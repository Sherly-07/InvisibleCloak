import cv2

camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("❌ Could not open the camera.")
    print("Check whether another app is using your camera.")
    exit()

while True:
    success, frame = camera.read()

    if not success:
        print("❌ Could not read a frame from the camera.")
        break

    cv2.imshow("Camera Test", frame)

    key = cv2.waitKey(1) & 0xFF

    # Press Q to quit
    if key == ord("q"):
        break

    # Close the window with X
    if cv2.getWindowProperty("Camera Test", cv2.WND_PROP_VISIBLE) < 1:
        break

camera.release()
cv2.destroyAllWindows()
