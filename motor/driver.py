"""
Low-level stepper driving over GPIO using a STEP/DIR driver board
(e.g. A4988, DRV8825) — the common setup for Raspberry Pi stepper builds.

Falls back to a simulated (no-op) mode when RPi.GPIO isn't available,
so this module can still be imported and tested on a regular PC.
"""

import time
import threading

try:
    import RPi.GPIO as GPIO
except ImportError:
    GPIO = None

import config
from motor.position import Position

_lock = threading.Lock()
position = Position()


def setup():
    if GPIO is None:
        print("RPi.GPIO not available — running in simulation mode (no real motor movement).")
        return
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(config.STEP_PIN, GPIO.OUT)
    GPIO.setup(config.DIR_PIN, GPIO.OUT)
    if config.ENABLE_PIN is not None:
        GPIO.setup(config.ENABLE_PIN, GPIO.OUT)
        GPIO.output(config.ENABLE_PIN, GPIO.LOW)  # most drivers: LOW = enabled


def _pulse_step(delay_s):
    if GPIO is None:
        time.sleep(delay_s)
        return
    GPIO.output(config.STEP_PIN, GPIO.HIGH)
    time.sleep(delay_s / 2)
    GPIO.output(config.STEP_PIN, GPIO.LOW)
    time.sleep(delay_s / 2)


def move_steps(steps, speed_sps=None):
    """
    Move `steps` steps (positive = one direction, negative = the other).
    Runs synchronously — call move_steps_async() from a web request instead.
    """
    speed_sps = speed_sps or config.DEFAULT_SPEED_SPS
    speed_sps = max(1, min(speed_sps, config.MAX_SPEED_SPS))
    delay_s = 1 / speed_sps

    direction = 1 if steps >= 0 else -1
    n = abs(steps)

    with _lock:
        if GPIO is not None:
            GPIO.output(config.DIR_PIN, GPIO.HIGH if direction > 0 else GPIO.LOW)
        for _ in range(n):
            _pulse_step(delay_s)
            position.advance(direction)


def move_steps_async(steps, speed_sps=None):
    t = threading.Thread(target=move_steps, args=(steps, speed_sps), daemon=True)
    t.start()
    return t


def cleanup():
    if GPIO is not None:
        GPIO.cleanup()
