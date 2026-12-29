from gpiozero import MotionSensor, LED, Buzzer
from datetime import datetime
from time import sleep, monotonic
from line_notify import send_line
from database import init_db, save_event, get_armed

pir = MotionSensor(17)
led = LED(21)
bz = Buzzer(5, active_high=False)

init_db()

last_motion = False
last_state = None
last_notify = float("-inf")
cooldown = 30

try:
    print("系統暖機中")
    sleep(60)
    print("防盜系統啟動")

    while True:
        armed = get_armed()

        if armed != last_state:
            if armed:
                print("已開啟防盜監控")
                last_notify = float("-inf")
            else:
                print("已解除防盜監控")

            last_state = armed

        if not armed:
            led.off()
            bz.off()
            last_motion = False
            sleep(0.2)
            continue

        motion = pir.motion_detected

        if motion and not last_motion:
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            print("偵測到人體移動")
            print(now)

            save_event(now, "人體移動")

            led.on()

            for i in range(3):
                bz.on()
                sleep(0.1)
                bz.off()
                sleep(0.3)

            led.off()

            message = (
                f"防盜系統異常警報！\n"
                f"偵測到人體移動\n"
                f"時間：{now}"
            )

            if monotonic() - last_notify >= cooldown:
                try:
                    send_line(message)
                    last_notify = monotonic()
                    print("LINE 通報成功")

                except Exception as error:
                    print("LINE 通報失敗：", error)

            else:
                print("冷卻時間內，暫不傳送 LINE")

        last_motion = motion
        sleep(0.2)

except KeyboardInterrupt:
    print("系統停止")

finally:
    led.off()
    bz.off()