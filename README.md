# Freenove 4WD Smart Car Server
This folder contains Python server and control code for the Freenove 4WD Smart Car Kit for Raspberry Pi.
## `mytobo.py`
`mytobo.py` is a robot control script that uses the car's ultrasonic and infrared sensors to perform simple obstacle avoidance and line-following behavior.
### What it does
- Initializes the ultrasonic sensor, infrared sensors, and motor controller.
- Continuously reads the distance to obstacles and the state of the line sensors.
- If an obstacle is detected within a threshold distance, the car stops and rotates until the obstacle is cleared.
- If no obstacle is present, the car follows a line using three infrared sensors:
  - All sensors off (`0, 0, 0`) → move forward
  - Left sensor on (`1, 0, 0`) → turn right
  - Right sensor on (`0, 0, 1`) → turn left
  - All sensors on (`1, 1, 1`) → rotate away from the last turn direction
### Key variables
- `speed`: motor power used for driving and turning.
- `obstacle_distance`: ultrasonic distance threshold in centimeters.
- `turn_deley`: small pause used during rotation.
- `rotate`: state flag for active obstacle avoidance.
- `turn_count`: counter for how many small rotation steps were taken while avoiding an obstacle.
- `last_turn`: remembers the last turn direction for recovery maneuvers.
### Helper functions
- `stop()`: stops all motors.
- `forward(speed)`: drives straight forward.
- `left(speed)`: turns left.
- `right(speed)`: turns right.
- `rotate_left(speed)`: rotates the car in place left.
- `rotate_right(speed)`: rotates the car in place right.
- `read_sensors()`: reads the ultrasonic distance and three infrared sensors.
### Running the script
Run the script from the `Server` folder with Python:
```bash
python mytobo.py
```
Press `Ctrl+C` to stop the program. When interrupted, the script closes the infrared sensor and stops the car.
## Requirements
Install these Python packages before running the script:
- `gpiozero` for infrared and ultrasonic sensor GPIO support
- `smbus` / `python3-smbus` for I2C communication with the PCA9685 motor driver

On Raspberry Pi, install dependencies with:
```bash
sudo apt update
sudo apt install python3-gpiozero python3-smbus i2c-tools
```

If you use `pip`, install:
```bash
pip install gpiozero smbus2
```

> Note: `gpiozero` may also require `RPi.GPIO` or `pigpio` depending on your Raspberry Pi configuration.
## Notes
- The script expects the following modules to exist in the same folder:
  - `ultrasonic.py`
  - `infrared.py`
  - `motor.py`
- Adjust `speed`, `obstacle_distance`, and `turn_deley` to tune behavior for your robot and environment.
