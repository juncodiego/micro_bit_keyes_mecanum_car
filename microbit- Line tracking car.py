from microbit import *
from keyes_mecanum_Car_V2 import *
mecanumCar = Mecanum_Car_Driver_V2()
display.off()

val_L = 0
val_C = 0
val_R = 0
last_direction="L"

def rotate_left():
    mecanumCar.Motor_Upper_L(0, 40)
    mecanumCar.Motor_Lower_L(0, 90)
    mecanumCar.Motor_Upper_R(1, 40)
    mecanumCar.Motor_Lower_R(1, 90)

def rotate_right():
    mecanumCar.Motor_Upper_L(1, 40)
    mecanumCar.Motor_Lower_L(1, 90)
    mecanumCar.Motor_Upper_R(0, 40)
    mecanumCar.Motor_Lower_R(0, 90)

def go_straight():
    mecanumCar.Motor_Upper_L(1, 50)
    mecanumCar.Motor_Lower_L(1, 50)
    mecanumCar.Motor_Upper_R(1, 50)
    mecanumCar.Motor_Lower_R(1, 50)

while True:
    val_L = pin3.read_digital()
    val_C = pin4.read_digital()
    val_R = pin10.read_digital()

    if val_L == 0 and val_R == 1:
        rotate_right()
        last_direction="R"
    elif val_L == 1 and val_R == 0:
        rotate_left()
        last_direction="L"
    elif val_C == 1:
        go_straight()
    elif last_direction == "L":
        rotate_left()
    else:
        rotate_right()
