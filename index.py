import random
import threading
import os
import cv2 as cv
from deepface import DeepFace
from playsound import playsound
i=random.randrange(0,5)
def angry():
       file='audio\\angry'
       lis=os.listdir('audio\\angry')
       f=os.path.join(file,lis[0])
       playsound(f)

def disgust():
       file='audio\\disgust'
       lis=os.listdir('audio\\disgust')
       f=os.path.join(file,lis[i])
       playsound(f)

def fear():
       file='audio\\fear'
       lis=os.listdir('audio\\fear')
       f=os.path.join(file,lis[0])
       playsound(f)
def happy():
       file='audio\\happy'
       lis=os.listdir('audio\\happy')
       f=os.path.join(file,lis[0])
       playsound(f)
def neutral():
       file='audio\\neutral'
       lis=os.listdir('audio\\neutral')
       f=os.path.join(file,lis[2])
       playsound(f)

def sad():
       file='audio\\sad'
       lis=os.listdir('audio\\sad')
       f=os.path.join(file,lis[2])
       playsound(f)

# def surprise():
#        file='audio\\surprise'
#        lis=os.listdir('audio\\surprise')
#        f=os.path.join(file,lis[i])
#        playsound(f)
try:
    capture= cv.VideoCapture(0)
    while True:
            isTrue, frame=capture.read()
            if isTrue:
                cv.imshow('Press the Q button  press enter to resume new one ',frame)
                key=cv.waitKey(1)& 0xFF
                if key==ord('q'):
                    cv.imwrite('capture.jpg',frame)
                    break
    img1=cv.imread('capture.jpg')
    result = DeepFace.analyze(img1, actions=['emotion'])
    a=result[0]['dominant_emotion']
    if a=='happy':
            print("happy")
            lis1=["AAANDAVAAA","JOIINGUNNU","TERRORRA","oolayidu","summma"]
            cv.putText(img1,lis1[0],(100,400),cv.FONT_HERSHEY_COMPLEX_SMALL,2.5,(225,0,0),4)
            cv.imshow('happy',img1)
            sound_thread = threading.Thread(target=happy)
            sound_thread.start()
    elif a=='angry':
            print("angryy cool down")
            lis1=["EVARRR AVARR","DONNA IRUKANUM","EGATHAAALAM","KILINJIDUCHI","RAAASCAL"]
            cv.putText(img1,lis1[0],(100,400),cv.FONT_HERSHEY_COMPLEX_SMALL,2.5,(255,0,0),4)
            cv.imshow('angry',img1)
            sound_thread = threading.Thread(target=angry)
            sound_thread.start()
    elif a=='disgust':
            print("dishustedd")
            lis1=["SATHARNAMAPPA","AVASARATHUKKU","SAATHIKKANUMA","LAVUTTA PARU","POIYE SOLLAMATA"]
            cv.putText(img1,lis1[i],(100,400),cv.FONT_HERSHEY_COMPLEX_SMALL,2.5,(255,0,0),4)
            cv.imshow('disgust',img1)
            sound_thread = threading.Thread(target=disgust)
            sound_thread.start()
    elif a=='fear':
            print("FEAR")
            lis1=["BASEMENT WEAK","AIYAAIYOOO","MAGANEEE","USUUUPETHIIII","ONUKUDITANGAIYA"]
            cv.putText(img1,lis1[0],(100,400),cv.FONT_HERSHEY_COMPLEX_SMALL,2.5,(255,0,0),4)
            cv.imshow('fear',img1)
            sound_thread = threading.Thread(target=fear)
            sound_thread.start()
    elif a=='sad':
            print("sad")
            lis1=["PONGA THAMBI","CARPENTARMADAIYA","COOOL DOWNN","OOH GOOD","KUSHTAMAPPA"]
            cv.putText(img1,lis1[2],(100,400),cv.FONT_HERSHEY_COMPLEX_SMALL,2.5,(255,0,0),4)
            cv.imshow('sad',img1)
            sound_thread = threading.Thread(target=sad)
            sound_thread.start()
#     elif a=='surprise':
#             print(" suprise  wooooowwww")
#             lis1=["happy","happy","happy","happy","happy"]
#             cv.putText(img1,lis1[i],(100,400),cv.FONT_HERSHEY_COMPLEX_SMALL,2.5,(255,255,255),4)
#             cv.imshow('surprise',img1)
#             sound_thread = threading.Thread(target=surprise)
#             sound_thread.start()
    elif a=='neutral':
            print('neutral')
            lis1=["PATHU EEE","......","KORANGUUU","PAYAASA","PAAADRI"]
            cv.putText(img1,lis1[2],(100,400),cv.FONT_HERSHEY_COMPLEX_SMALL,2.5,(255,0,0),4)
            cv.imshow('neutral',img1)
            sound_thread = threading.Thread(target=neutral)
            sound_thread.start()
    cv.waitKey(0)
    capture.release()
    cv.destroyAllWindows()
except Exception as e:
        print('Happy',e)
        lis1=["AAANDAVAAA","VERY HAPPY","JOIINGUNNU","TERRORRA","SUUNA PAAANA"]
        cv.putText(img1,lis1[0],(100,400),cv.FONT_HERSHEY_COMPLEX_SMALL,2.5,(255,0,0),4)
        cv.imshow('e',img1)
        sound_thread = threading.Thread(target=happy)
        sound_thread.start()
        cv.waitKey(0)
print("END GAME")

