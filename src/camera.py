from pybricks.hubs import PrimeHub
from pybricks.parameters import Port
from pybricks.tools import wait

from pupremote_hub import PUPRemoteHub


hub = PrimeHub()

print("Warte auf OpenMV...")
wait(1000)

camera = PUPRemoteHub(
    Port.A
)

camera.add_command(
    "read",
    to_hub_fmt="BBBBBBBBBBBB"
)


def read_color_field():
    values = camera.call(
        "read",
        wait_ms=1500
    )

    return list(values)


def print_color_field(values):
    print("---- Feld vom SPIKE ----")
    print(values[0:3])
    print(values[3:6])
    print(values[6:9])
    print(values[9:12])


field = read_color_field()

print_color_field(field)

print ("completed test")