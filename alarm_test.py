from gpiozero import LED, Buzzer
from time import sleep

led = LED(21)
bz = Buzzer(5, active_high=False)

led.on()
bz.on()

sleep(3)

led.off()
bz.off()