from ultrasonic import Ultrasonic
from motor import Ordinary_Car
from infrared import Infrared
import time
from gpiozero import OutputDevice
from buzzer import Buzzer

#Name: Arkady & Deo
# Movement and sensor thresholds
speed = 550
obstacle_distance = 30
turn_deley = 0.05

# Initialize hardware interfaces for ultrasonic, motor, and infrared sensors
sensor = Ultrasonic()
car = Ordinary_Car()
ir = Infrared()
buzzer = Buzzer()


def stop():
    """Stop all motors so the car remains idle."""
    car.set_motor_model(0, 0, 0, 0)


def forward(speed):
    """Drive the car straight forward at the specified speed."""
    car.set_motor_model(-speed, -speed, -speed, -speed)


def left(speed):
    """Turn the car left by adjusting the left-side motors."""
    car.set_motor_model(speed, 0, -speed, 0)


def right(speed):
    """Turn the car right by adjusting the right-side motors."""
    car.set_motor_model(-speed, 0, speed, 0)


def rotate_left(speed):
    """Rotate the car in place to the left."""
    car.set_motor_model(speed, speed, -speed, -speed)


def rotate_right(speed):
    """Rotate the car in place to the right."""
    car.set_motor_model(-speed, -speed, speed, speed)


def read_sensors():
    """Read distance from the ultrasonic sensor and values from line sensors."""
    distance_cm = sensor.get_distance()
    infrared_value = ir.read_all_infrared()
    infrared_left = ir.read_one_infrared(1)
    infrared_middle = ir.read_one_infrared(2)
    infrared_right = ir.read_one_infrared(3)
    return distance_cm, infrared_left, infrared_middle, infrared_right

# Flags used to track obstacle avoidance state
rotate = False
turn_count = 0
last_turn = "left"
try:
    while True:
        distance_cm, infrared_left, infrared_middle, infrared_right = read_sensors()
        
        for _ in range(4):
                    volume = 10.0
                    buzzer.set_state(True)        # Turn on the buzzer
                    time.sleep(0.1)               # Wait for 0.1 second
                    buzzer.set_state(False)       # Turn off the buzzer
                    time.sleep(0.1)     



        # Obstacle detection and avoidance
        if distance_cm is not None and distance_cm < obstacle_distance:
            if not rotate:
                stop()
                rotate = True
                turn_count = 0
            else:
                rotate_left(speed)
                time.sleep(turn_deley)
                stop()
                time.sleep(0.02)
                turn_count += 1
                distance_cm, infrared_left, infrared_middle, infrared_right = read_sensors()

            # Keep rotating until the obstacle is no longer too close
            if distance_cm is not None and distance_cm < obstacle_distance:
                continue

            # After avoiding the obstacle, realign and resume forward motion
            forward(speed)
            time.sleep(0.8)
            rotate_right(speed)
            time.sleep(turn_count * turn_deley)
            forward(speed)
            time.sleep(1)
            rotate = False
            continue

        # Line-following behavior based on infrared sensor readings
        if infrared_left == 0 and infrared_middle == 0 and infrared_right == 0:
            forward(speed)
            last_turn = "straight"
        elif infrared_left == 1 and infrared_middle == 0 and infrared_right == 0:
            right(speed)
            last_turn = "left"
        elif infrared_left == 0 and infrared_middle == 0 and infrared_right == 1:
            left(speed)
            last_turn = "right"
        elif infrared_left == 1 and infrared_middle == 1 and infrared_right == 1:
            # If all sensors detect the line, rotate away from the last turn direction
            if last_turn == "left":
                rotate_right(speed)
            else:
                rotate_left(speed)

except KeyboardInterrupt:
    # stop when the program is stopped manually
    ir.close()
    print("\nEnd of program")
    stop()
