import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BCM)
trigPin=24
echoPin=23
buzzer=25

GPIO.setup(trigPin, GPIO.OUT)  
GPIO.setup(echoPin, GPIO.IN)
GPIO.setup(buzzer, GPIO.OUT)

try:
    while True:
        GPIO.output(trigPin, 0)
        time.sleep(2E-6)
        GPIO.output(trigPin, 1)
        time.sleep(10E-6)
        GPIO.output(trigPin, 0)
        while GPIO.input(echoPin) == 0:
            pass
        echoStartTime = time.time() 
        while GPIO.input(echoPin) == 1:
            pass
        echoStopTime = time.time() 
        SignalTravelTime = echoStopTime - echoStartTime
        Distance = (SignalTravelTime*(340*100))/2
        print(int(Distance), "cm")
        time.sleep(.2)
        if Distance >= 200:
            GPIO.output(buzzer, 0)
            time.sleep(1)
        if 200 < Distance >= 150:
            GPIO.output(buzzer, 1)
            time.sleep(0.1)
            GPIO.output(buzzer, 0)
            time.sleep(0.9)
        if 150 < Distance >= 100:
            GPIO.output(buzzer, 1)
            time.sleep(0.2)
            GPIO.output(buzzer, 0)
            time.sleep(0.8)
        if 100 < Distance >= 70:
            GPIO.output(buzzer, 1)
            time.sleep(0.3)
            GPIO.output(buzzer, 0)
            time.sleep(0.7)
        if 70 < Distance >= 40:
            GPIO.output(buzzer, 1)
            time.sleep(0.5)
            GPIO.output(buzzer, 0)
            time.sleep(0.5)
        if 40 < Distance >= 20:
            GPIO.output(buzzer, 1)
            time.sleep(0.7)
            GPIO.output(buzzer, 0)
            time.sleep(0.3)
        if Distance < 20:
            GPIO.output(buzzer, 1)
            time.sleep(0.9)
            GPIO.output(buzzer, 0)
            time.sleep(0.1)
except KeyboardInterrupt():
    GPIO.cleanup()
    print("Cleared")