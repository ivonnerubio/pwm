from robot_hat import PWM
import time


thumb = 0
index = 2
middle = 4
ring = 6
pinky = 8

     

def open():
     p = PWM(8)
     p.freq(50)
     p.pulse_width_percent(10)
     print("servo moved 90 degrees")
     time.sleep(0.1)
     
     p = PWM(6)
     p.freq(50)
     p.pulse_width_percent(10)
     print("servo moved 90 degrees")
     time.sleep(0.1)

     p = PWM(4)
     p.freq(50)
     p.pulse_width_percent(10)
     print("servo moved 90 degrees")
     time.sleep(0.1)
   
     
     p = PWM(2)
     p.freq(50)
     p.pulse_width_percent(10)
     print("servo moved 90 degrees")
     time.sleep(0.1)
     
     p = PWM(0)
     p.freq(50)
     p.pulse_width_percent(5)
     print("servo moved 90 degrees")
     time.sleep(0.1)
     
def close():
     p = PWM(8)
     p.freq(50)
     p.pulse_width_percent(5)
     print("servo moved 90 degrees")
     time.sleep(0.1)
     
     p = PWM(6)
     p.freq(50)
     p.pulse_width_percent(5)
     print("servo moved 90 degrees")
     time.sleep(0.1)

     p = PWM(4)
     p.freq(50)
     p.pulse_width_percent(5)
     print("servo moved 90 degrees")
     time.sleep(0.1)
     
     p = PWM(2)
     p.freq(50)
     p.pulse_width_percent(5)
     print("servo moved 90 degrees")
     time.sleep(0.1)
     
     p = PWM(0)
     p.freq(50)
     p.pulse_width_percent(10)
     print("servo moved 90 degrees")
     time.sleep(1)


def middle():
     p = PWM(4)
     p.freq(50)
     p.pulse_width_percent(10)
     print("servo moved 90 degrees")
     time.sleep(3)
     
       
def middle_close():
     p = PWM(4)
     p.freq(50)
     p.pulse_width_percent(5)
     print("servo moved 90 degrees")
     time.sleep(1)
     
     
     
def lets_rock():
     p = PWM(8)
     p.freq(50)
     p.pulse_width_percent(10)
     print("servo moved 90 degrees")
     time.sleep(0.1)
     
     p = PWM(2)
     p.freq(50)
     p.pulse_width_percent(10)
     print("servo moved 90 degrees")
     time.sleep(0.1)
     
     p = PWM(0)
     p.freq(50)
     p.pulse_width_percent(5)
     print("servo moved 90 degrees")
     time.sleep(0.1)
     

def lets_rock_spam():
     p = PWM(8)
     p.freq(50)
     p.pulse_width_percent(10)
     print("servo moved 90 degrees")
     time.sleep(0.1)
     
     p = PWM(2)
     p.freq(50)
     p.pulse_width_percent(10)
     print("servo moved 90 degrees")
     time.sleep(0.1)
     
     p = PWM(0)
     p.freq(50)
     p.pulse_width_percent(5)
     print("servo moved 90 degrees")
     time.sleep(0.1)
     
     p = PWM(8)
     p.freq(50)
     p.pulse_width_percent(5)
     print("servo moved 90 degrees")
     time.sleep(0.1)
     
     p = PWM(2)
     p.freq(50)
     p.pulse_width_percent(5)
     print("servo moved 90 degrees")
     time.sleep(0.1)
     
     p = PWM(0)
     p.freq(50)
     p.pulse_width_percent(10)
     print("servo moved 90 degrees")
     time.sleep(0.1)
     
open()
close()
middle()
middle_close()

lets_rock_spam()
