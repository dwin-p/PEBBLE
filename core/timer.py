"""
Study Timer

This is a simple timer to manage study sessions
It allows you to set a duration, start/pause/reset the timer, and check if the session is completed.
The timer is designed to be updated regularly (e.g., in a main loop) to keep track of the remaining time.
"""
from time import time


class StudyTimer:
    def __init__(self):
        self.duration_seconds = 0
        self.remaining_seconds = 0
        self.running = False
        self.completed = False
        self._last_update_time = None

    # ---------------------------
    # Setup
    # ---------------------------

    def set_minutes(self, minutes):
        """
        Set the timer duration in minutes.
        """
        self.duration_seconds = int(minutes * 60)
        self.remaining_seconds = self.duration_seconds
        self.completed = False
        self.running = False

    # ---------------------------
    # Control
    # ---------------------------

    def start(self):
        """
        Start or resume the timer.
        """
        if self.remaining_seconds > 0:
            self.running = True
            if self._last_update_time is None:
                self._last_update_time = time()

    def pause(self):
        """
        Pause the timer.
        """
        self.running = False
        self._last_update_time = None

    def reset(self):
        """
        Reset timer to original duration.
        """
        self.remaining_seconds = self.duration_seconds
        self.running = False
        self.completed = False

    # ---------------------------
    # Update Logic
    # ---------------------------

    def update(self, allow_countdown=True):
        """
        Update timer state.
        Only counts down if:
            - running is True
            - allow_countdown is True
        """
        if not self.running or not allow_countdown or self.completed:
            # Still update internal time reference to prevent jump
            self._last_update_time = time()
            return

        current_time = time()

        if self._last_update_time is None:
            self._last_update_time = current_time
            return

        delta = current_time - self._last_update_time
        self._last_update_time = current_time

        self.remaining_seconds = max(0, self.remaining_seconds - delta)

        if self.remaining_seconds == 0:
            self.running = False
            self.completed = True

    # ---------------------------
    # Helpers
    # ---------------------------

    def is_completed(self):
        return self.completed

    def is_running(self):
        return self.running

    def get_time_str(self):
        """
        Return remaining time formatted as MM:SS.
        """
        total = int(self.remaining_seconds)
        minutes = total // 60
        seconds = total % 60
        return f"{minutes:02d}:{seconds:02d}"

    def get_remaining_seconds(self):
        return int(self.remaining_seconds)