from Subsystems.Drivetrain import Drivetrain
import time
import board
from pathlib import Path
import json
import digitalio

config_path = Path(__file__).resolve().parents[1] / "config" / "config.json"

with config_path.open("r", encoding="utf-8") as config_file:
    config = json.load(config_file)

pin_number = config["INITIALIZE_SWITCH"]
max_speed = config["drivetrain"]["MAX_SPEED"]
board_pin = getattr(board, f"GP{pin_number}")
switch = digitalio.DigitalInOut(board_pin)
switch.direction = digitalio.Direction.INPUT
switch.pull = digitalio.Pull.UP

while True:
    drivetrain = Drivetrain()
    if not switch.value:  # Check if the switch is flipped (active low)
        drivetrain.set_speed(max_speed/2, max_speed/2)  # Set motor speed to 50%
        time.sleep(2)  # Run motor for 2 seconds
        drivetrain.stop()  # Stop the motor
        time.sleep(1)  # Wait for 1 second
        drivetrain.set_speed(-max_speed/2, -max_speed/2)  # Set motor speed to -50% (reverse)
        time.sleep(2)  # Run motor in reverse for 2 seconds
        drivetrain.stop()  # Stop the motor
        time.sleep(1)  # Wait for 1 second