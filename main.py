# Author: Nurjahan Nipa
# Email: nurjahannipa751@gmail.com

from machine import Pin, PWM
from time import sleep

e1 = PWM(Pin(28))
m1 = Pin(27, Pin.OUT)
e2 = PWM(Pin(26))
m2 = Pin(22, Pin.OUT)

e1.freq(1000)
e2.freq(1000)

SPEED = 45000
LONG_SIDE_SEC = 2.0

def stop():
    e1.duty_u16(0)
    e2.duty_u16(0)

def drive_forward(duration):
    m1.value(0)
    m2.value(0)
    e1.duty_u16(SPEED)
    e2.duty_u16(SPEED)
    sleep(duration)
    stop()

sleep(2)
drive_forward(LONG_SIDE_SEC)
