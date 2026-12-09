import time


class GameClock:
    """Class: uses time.monotonic for elapse real world time.
    Instance Variables:
        @game_time: the simulated game time measured in seconds
        @speed: a time mutliplier factor
        @last_real_time: last recorded real-world time stamp
        @previous_speed: speed to remember when paused
    """

    def __init__(self, speed=1.0, real_clock=time.monotonic):
        """Initializer: appropriately sets the instance time variables.
        default value for speed is 1.0
        default value for real_clock is time.monotonic"""

        self.real_clock = real_clock

        self.game_time = 0.0

        self.speed = speed

        self.last_real_time = self.real_clock()

        self.previous_speed = speed

    def now(self):
        """Accessor function: returns the current simulated game time."""

        current_real_time = self.real_clock()

        elapsed_real = current_real_time - self.last_real_time

        self.game_time += elapsed_real * self.speed

        self.last_real_time = current_real_time

        return self.game_time

    def advance(self, seconds):
        """Mutator Function: manually advances the simulated game time in seconds. Going back in
        time is not allowed so we will add a check for that. A call to self.now() is first made to
        update all instance time variables."""

        self.now()
        self.game_time += seconds

        return self.game_time

    def set_speed(self, multiplier):
        """Mutator Function: this function is so that we can set our own time speed for demo
        purposes or future in game implementations. To incement time manually refer to advance().
        A call to self.now() is used to update all instance time variables.
        """

        if multiplier < 0:
            raise ValueError("speed cannot be negative.")

        self.now()

        if multiplier > 0:
            self.previous_speed = multiplier

        self.speed = multiplier

    def pause(self):
        """Mutator Function: pauses the simulated game time."""

        if self.speed > 0:
            self.previous_speed = self.speed

        self.set_speed(0)

    def resume(self):
        """Mutator Function: resumes the simulated game time"""

        if self.speed == 0:
            self.set_speed(self.previous_speed)

    def get_speed(self):
        "Accessor Function: returns the speed of the simulated game time." ""
        return self.speed
