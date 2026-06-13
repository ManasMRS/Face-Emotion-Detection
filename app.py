import cv2

face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
cap = cv2.VideoCapture(0)
while True:
    ret, frame = cap.read()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.1, 5)
    """
    detectMultiScale() - scan & detect faces
    1.1 balane, not too slow, blind  

    """

    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)

        """
        face =[
        (100,150,80,80) face1
        (200,250,80,80) face2
        ]
        x - how far from left
        y - how far from top
        w - width of the face
        h - height of the face
        (x,y) - top left corner of the rectangle
        (x+w, y+h) - bottom right corner of the rectangle
        (255,0,0) - color of the rectangle (blue in BGR format)
        2 - thickness of the rectangle
        """
    cv2.imshow('frame', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()