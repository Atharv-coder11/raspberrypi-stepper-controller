"""
Thread-safe tracker for the motor's current step position, with
conversion helpers to degrees and revolutions.
"""

import threading

import config


class Position:
    def __init__(self):
        self._steps = 0
        self._lock = threading.Lock()

    def advance(self, direction):
        with self._lock:
            self._steps += direction

    def reset(self):
        with self._lock:
            self._steps = 0

    @property
    def steps(self):
        with self._lock:
            return self._steps

    @property
    def degrees(self):
        total_steps_per_rev = config.STEPS_PER_REV * config.MICROSTEPPING
        return (self.steps / total_steps_per_rev) * 360

    @property
    def revolutions(self):
        total_steps_per_rev = config.STEPS_PER_REV * config.MICROSTEPPING
        return self.steps / total_steps_per_rev
