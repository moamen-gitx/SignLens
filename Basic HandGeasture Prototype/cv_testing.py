import cv2 as cv
import datetime as dt

cam = cv.VideoCapture(0)


if cam.isOpened() == True:
    print("Camera is opened successfully")
    ret, frame = cam.read()
    if ret == True:
        print("Camera is working")
        res = [ret, type(frame), frame.shape]
        res[0] = "Working"

    else:
        res = [ret, type(frame), frame.shape]
        res[0] = "Not Working"

    print(f"Shape: {res[2]}")

else:
    print("Camera is not opened")
    exit()


while True:
    ret, frame = cam.read()


    if ret == True:
        m_frame = cv.flip(frame, 1)
        cv.imshow("Camera Window Test", m_frame)

        
        if cv.waitKey(1) & 0xFF == ord('q'):
            break
    else:
        print("Camera is not working")
        break

cam.release()
cv.destroyAllWindows()

name = input("What is your name? ")
exp = input("How was your experience with the camera? ")
day = dt.date.today()
timenow = dt.datetime.now().strftime("%I:%M %p")


feedback = open("feedback.txt", "a")
feedback.write(f"Name: {name} \t Experience: {exp} \t Date: {day} \t Time: {timenow} \n"
               f"Camera Status: {res[0]} \t Shape: {res[2]} \n\n\n")
feedback.close()



