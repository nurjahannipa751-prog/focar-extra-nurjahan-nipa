# Author: Nurjahan Nipa
# Email: nurjahannipa751@gmail.com

from machine import Pin, PWM
from time import sleep

# Motor 1 (GP28 = E1 speed, GP27 = M1 direction)
e1 = PWM(Pin(28))
m1 = Pin(27, Pin.OUT)

# Motor 2 (GP26 = E2 speed, GP22 = M2 direction)
e2 = PWM(Pin(26))
m2 = Pin(22, Pin.OUT)

e1.freq(1000)
e2.freq(1000)

# Calibration values (tune on your floor)
SPEED_1 = 45000          # PWM duty cycle (0 - 65535)
SPEED_2 = 45000          # Adjust slightly if car drifts left/right
LONG_SIDE_SEC = 2.0      # Time to drive long side
SHORT_SIDE_SEC = 1.2     # Time to drive short side
TURN_90_SEC = 0.55       # Time to pivot 90 degrees

def stop():
    e1.duty_u16(0)
    e2.duty_u16(0)

def drive_forward(duration):
    m1.value(0)          # Change to 1 if Motor 1 spins backward
    m2.value(0)          # Change to 1 if Motor 2 spins backward
    e1.duty_u16(SPEED_1)
    e2.duty_u16(SPEED_2)
    sleep(duration)
    stop()

def turn_right(duration):
    m1.value(0)          # Forward
    m2.value(1)          # Reverse (pivots in place)
    e1.duty_u16(SPEED_1)
    e2.duty_u16(SPEED_2)
    sleep(duration)
    stop()

# 2-second startup delay after turning on battery
sleep(2)

# Drive all 4 sides of the rectangle to return to start
route_sides = [LONG_SIDE_SEC, SHORT_SIDE_SEC, LONG_SIDE_SEC, SHORT_SIDE_SEC]

for side_duration in route_sides:
    drive_forward(side_duration)
    sleep(0.3)                  # Stop briefly at corner
    turn_right(TURN_90_SEC)     # Turn 90 degrees for next section
    sleep(0.3)
