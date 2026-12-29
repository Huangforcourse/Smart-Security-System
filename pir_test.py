from gpiozero import MotionSensor
from time import sleep

pir = MotionSensor(17)

sleep(60)

while True:
    if pir.motion_detected:
        print("偵測到人體移動")
    else:
        print("未偵測到移動")

    sleep(1)