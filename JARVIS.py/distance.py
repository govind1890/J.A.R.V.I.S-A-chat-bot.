import cv2
import math
from cvzone.HandTrackingModule    import HandDetector
import numpy as np 
from numpy import interp
import cvzone

cap= cv2.VideoCapture(0)
cap.set(3,1080)
cap.set(4,720)

Detector= HandDetector(detectionCon=0.8, maxHands=1)

x=[300,245,200,170,145,130,112,103,93,87,86,75,67,62,59,57]
y=[15,20,25,30,35,40,45,50,55,60,65,70,75,80,85,90]

coff= np.polyfit(x,y,2)

while True:
    sucess, img= cap.read()
    hands, img= Detector.findHands(img)

    if hands:
        lmList= hands[0]['lmList']
        x,y,w,h= hands[0]['bbox']

        x1, y1, z1= lmList[5]
        x2, y2, z2= lmList[17]

        x3=((x1+x2)/2)
        y3=((y1+y2)/2)
        # print(x3)
        
        value= interp(x3,[-25, 1400],[50,110])
        value1= interp(y3,[-40,770],[120,60])
        print(value,value1)

        distance= int(math.sqrt((y2-y1)**2+(x2-x1)**2))

        A,B,C= coff
        distanceCM= A*distance**2 + B*distance + C

        #print(distanceCM)
        #cv2.rectangle(img,(x,y),(x+w,y+h),(0,0,255),5)
        cvzone.putTextRect(img,f"{int(distanceCM)} cm", (x+5,y-10))


    cv2.imshow("Img",img)
    cv2.waitKey(1)

 