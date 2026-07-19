"""
Hardware & server configuration for the Raspberry Pi Stepper Motor Controller.
Adjust pin numbers and motor specs to match your wiring/hardware.
"""

# ---- GPIO pins (BCM numbering) ----
STEP_PIN = 20
DIR_PIN = 21
ENABLE_PIN = 16          # set to None if your driver board has no enable pin

# ---- Motor characteristics ----
STEPS_PER_REV = 200      # 1.8-degree stepper = 200 full steps/rev; change for your motor
MICROSTEPPING = 1        # match your driver's microstep jumpers (1, 2, 4, 8, 16...)

# ---- Motion limits ----
DEFAULT_SPEED_SPS = 400  # steps per second
MAX_SPEED_SPS = 2000

# ---- Flask server ----
HOST = "0.0.0.0"         # 0.0.0.0 makes it reachable from other devices on Wi-Fi
PORT = 5000
DEBUG = False
