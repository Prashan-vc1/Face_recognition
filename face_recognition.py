import cv2

face_capture =cv2.CascadeClassifier("C:/Users/wwwpr/AppData/Local/Programs/Python/Python313/Lib/site-packages/cv2/data/haarcascade_frontalface_default.xml")

video_capture = cv2.VideoCapture(0)
while True:
    ret , video_data = video_capture.read()
    color = cv2.cvtColor(video_data , cv2.COLOR_BGR2GRAY)
    face = face_capture.detectMultiScale(color , scaleFactor= 1.3 , minNeighbors= 5 ,minSize=(30 , 30) , flags=cv2.CASCADE_SCALE_IMAGE)
    for (x , y , w , h) in face:
        cv2.rectangle(video_data , (x , y) , (x+w , y+h) , (0 , 255 , 0) , 2)
        cv2.putText(video_data , "YOUR FACE IS HERE" , (x , y) , cv2.FONT_HERSHEY_SIMPLEX , 1 , (0 , 255 , 0) , 2)
    cv2.imshow("video_live" , video_data)
    if cv2.waitKey(10)  == ord('c'):
        break
video_capture.release()