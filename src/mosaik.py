from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

drive_base = None
lift_motor = None
clamb_motor = None
clamb_motor2 = None

# HELPER

def setup(driveBase,liftMotor,ClambMotor,ClambMotor2):
    global drive_base,lift_motor,clamb_motor,clamb_motor2

    drive_base = driveBase
    lift_motor = liftMotor
    clamb_motor = ClambMotor
    clamb_motor2 = ClambMotor2

def yawReset():
    drive_base.stop()
    hub.imu.reset_heading(0)
    hub.speaker.beep()

def lift(direction):
    # Positve = Up // Negative = Down
    lift_motor.run_angle(1000, 190 * direction)

def reset_lift():
    lift(-1)

def start_lift():
    lift(1)

def clamb_on():
    clamb_motor.run_angle(900,120)
    clamb_motor2.run_angle(900,120)

def clamb_off():
    clamb_motor.run_angle(900,-120)
    clamb_motor2.run_angle(900,-120)

# MAIN

## First Stock Row (Double Blocks)
def whiteFirstTwoBlocksRight():
    # Drive from base to white
    drive_base.straight(300)
    drive_base.turn(-90)
    drive_base.straight(-400)
    yawReset()
    drive_base.straight(135)
    drive_base.turn(90)
    drive_base.straight(130)
    # Pickup said Blocks
    start_lift()
    drive_base.straight(50)
    reset_lift()
    wait(2000)
    clamb_on()
    drive_base.straight(-50)

    # Restesting purpose
    clamb_off()

def whiteFirstTwoBlocksLeft():
    # Drive from base to white
    drive_base.straight(300)
    drive_base.turn(-90)
    drive_base.straight(-400)
    yawReset()
    drive_base.straight(80)
    drive_base.turn(90)
    drive_base.straight(130)
    # Pickup said Blocks
    start_lift()
    drive_base.straight(50)
    reset_lift()
    wait(2000)
    clamb_on()
    drive_base.straight(-50)

    # Restesting purpose
    clamb_off()

def greenFirstTwoBlocksRight():
    # Drive from base to green
    drive_base.straight(300)
    drive_base.turn(-90)
    drive_base.straight(-400)
    yawReset()
    drive_base.straight(274)
    drive_base.turn(90)
    drive_base.straight(130)
    # Pickup said Blocks
    start_lift()
    drive_base.straight(50)
    reset_lift()
    wait(2000)
    clamb_on()
    drive_base.straight(-50)

    # Restesting purpose
    clamb_off()

def greenFirstTwoBlocksLeft():
    # Drive from base to green
    drive_base.straight(300)
    drive_base.turn(-90)
    drive_base.straight(-400)
    yawReset()
    drive_base.straight(226)
    drive_base.turn(90)
    drive_base.straight(130)
    # Pickup said Blocks
    start_lift()
    drive_base.straight(50)
    reset_lift()
    wait(2000)
    clamb_on()
    drive_base.straight(-50)

    # Restesting purpose
    clamb_off()

def blueFirstTwoBlocksRight():
    # Drive from base to green
    drive_base.straight(300)
    drive_base.turn(-90)
    drive_base.straight(-400)
    yawReset()
    drive_base.straight(369)
    drive_base.turn(90)
    drive_base.straight(130)
    # Pickup said Blocks
    start_lift()
    drive_base.straight(50)
    reset_lift()
    wait(2000)
    clamb_on()
    drive_base.straight(-50)

    # Restesting purpose
    clamb_off()

def blueFirstTwoBlocksLeft():
    # Drive from base to green
    drive_base.straight(300)
    drive_base.turn(-90)
    drive_base.straight(-400)
    yawReset()
    drive_base.straight(418)
    drive_base.turn(90)
    drive_base.straight(130)
    # Pickup said Blocks
    start_lift()
    drive_base.straight(50)
    reset_lift()
    wait(2000)
    clamb_on()
    drive_base.straight(-50)

    # Restesting purpose
    clamb_off()

def yellowFirstTwoBlocksRight():
    # Drive from base to green
    drive_base.straight(300)
    drive_base.turn(-90)
    drive_base.straight(-400)
    yawReset()
    drive_base.straight(560)
    drive_base.turn(90)
    drive_base.straight(130)
    # Pickup said Blocks
    start_lift()
    drive_base.straight(50)
    reset_lift()
    wait(2000)
    clamb_on()
    drive_base.straight(-50)

    # Restesting purpose
    clamb_off()

def yellowFirstTwoBlocksLeft():
    # Drive from base to green
    drive_base.straight(300)
    drive_base.turn(-90)
    drive_base.straight(-400)
    yawReset()
    drive_base.straight(512)
    drive_base.turn(90)
    drive_base.straight(130)
    # Pickup said Blocks
    start_lift()
    drive_base.straight(50)
    reset_lift()
    wait(2000)
    clamb_on()
    drive_base.straight(-50)

    # Restesting purpose
    clamb_off()

## First Stock Row (Single Blocks)

def whiteFirstSingleBlockLeft():  
    drive_base.straight(250)
    drive_base.turn(-90)
    drive_base.straight(-400)
    yawReset()
    drive_base.straight(30)
    drive_base.turn(97)
    drive_base.straight(180)
    start_lift()
    drive_base.straight(50)
    reset_lift()
    clamb_on()
    wait(2000)
    drive_base.straight(-50)
    clamb_off()

