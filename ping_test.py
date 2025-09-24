import Jetson.GPIO as GPIO
import time

PIN = 33
GPIO.setmode(GPIO.BOARD)
GPIO.setup(PIN, GPIO.IN)

start_time = 0

def rising(channel):
    global start_time
    start_time = time.monotonic_ns()

def falling(channel):
    global start_time
    pulse_us = (time.monotonic_ns() - start_time)/1000
    print(f"Pulse width: {pulse_us:.1f} µs")

GPIO.add_event_detect(PIN, GPIO.RISING, callback=rising)
GPIO.add_event_detect(PIN, GPIO.FALLING, callback=falling)

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    GPIO.cleanup()
