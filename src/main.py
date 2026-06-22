from pybricks.parameters import Direction, Port, Stop
from pybricks.pupdevices import Motor
from pybricks.robotics import DriveBase
from pybricks.tools import wait

from pybricks.hubs import PrimeHub
from pybricks.parameters import Axis
from pupremote_hub import PUPRemoteHub

# Set up.
motor_right = Motor(Port.D, Direction.CLOCKWISE)
motor_left = Motor(Port.B, Direction.COUNTERCLOCKWISE)
drive_base = DriveBase(motor_left, motor_right, 56, 163)
lift_motor = Motor(Port.F)
clamb_motor = Motor(Port.C,Direction.COUNTERCLOCKWISE)
clamb_motor2 = Motor(Port.E,Direction.CLOCKWISE)

hub = PrimeHub(top_side=Axis.Z, front_side=Axis.Y)

def yawReset():
    drive_base.stop()
    hub.imu.reset_heading(0)
    hub.speaker.beep()

def lift(direction):
    # Positve = Up // Negative = Down
    lift_motor.run_angle(1000, 190 * direction)

def reset_lift():
    lift(-1.1)

def reset_lift_NOWAIT():
    lift_motor.run_angle(1000,190 * -1.1,wait=False)

def start_lift():
    lift(1.1)

def start_lift_NOWAIT():
    lift_motor.run_angle(1000,190, * 1.1, wait=False)

def clamb_on():
    clamb_motor.run_angle(900,105,wait=True)
    clamb_motor2.run_angle(900,105,wait=True)

def clamb_off(amount=-105):
    clamb_motor.run_angle(900,-105,wait=True)
    clamb_motor2.run_angle(900,-105,wait=True)

#The main program starts here.
def task1():
    # First Task
    #Drive to Bucket
    drive_base.turn(-15)
    drive_base.straight(230)
    drive_base.turn(15)
    drive_base.straight(700)
    drive_base.turn(-90)
    drive_base.straight(-20)
    # Pick up Bucket
    start_lift()
    drive_base.straight(20)
    drive_base.turn(90)
    drive_base.straight(570)
    motor_right.run_angle(1000, -530)

def task2():
    # Deliver Bucket
    drive_base.turn(-20)
    reset_lift()
    drive_base.turn(20)
    drive_base.straight(50)
    drive_base.turn(-180)
    drive_base.straight(-300)
    yawReset()
    drive_base.straight(130)
    drive_base.turn(90)
    drive_base.straight(-160)
    drive_base.turn(-90)
    # Triangle Pickup
    start_lift()
    drive_base.turn(90)
    drive_base.straight(-1120)
    reset_lift()

def task3():
    drive_base.straight(750)
    drive_base.turn(90)
    drive_base.straight(130)
    drive_base.straight(-20)
    drive_base.turn(90)
    drive_base.straight(300)

def hc_mosaic():
    drive_base.settings(100)
    # Start to first yellow line
    drive_base.straight(25)
    drive_base.turn(-90)
    drive_base.straight(70)
    # Pick Up first yellow line
    start_lift()
    drive_base.straight(45)
    reset_lift()
    clamb_on()
    wait(500)
    # Pick up second yellow line
    start_lift()
    drive_base.straight(55)
    lift(-.5)
    clamb_off()
    lift(-.6)
    wait(200)
    clamb_on()
    wait(500)
    # Pick up first blue line
    start_lift()
    drive_base.straight(95)
    lift(-.5)
    clamb_off(-110)
    wait(200)
    lift(-.6)
    clamb_on()
    wait(500)
    # Pick up second blue line
    start_lift()
    drive_base.straight(55)
    lift(-.5)
    clamb_off()
    wait(200)
    lift(-.6)
    clamb_on()
    wait(500)
    drive_base.settings(400)
    # Go to Mosaic
    drive_base.turn(90)
    drive_base.straight(300)
    drive_base.turn(-90)
    drive_base.straight(138)
    drive_base.turn(90)
    drive_base.straight(580)
    # Deliver


def task():
    hc_mosaic()
    #task1()
    #task2()
    #task3()

drive_base.use_gyro(True)

task()