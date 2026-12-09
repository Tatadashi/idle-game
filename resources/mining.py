import time


class MiningOperation:
    """
    MiningOperation class will be used to keep track of the resource specified by
    instance variable resource_name and the amount of accumulated resorces which is a product of the
    specified generation_rate and the time elapsed.
    """

    def __init__(self, resource_name, generation_rate, clock):
        """
        initializer: the amount of accumulated resources is set to 0.0, self.is_active is False and
        the resource must therefore be made active before processing using a call to start(). A time
        stamp of last_updated is set for initialization purposes but will be officially set in the
        call to start().
        """
        self.resource_name = resource_name
        self.generation_rate = generation_rate
        self.clock = clock

        self.accumulated = 0.0
        self.is_active = False

        self.last_updated = self.clock.now()

    def start(self):
        """
        start(): function will set the current mining operation to active using the is_active
        boolean instance variable. The last_updated instance variable is also set to the current
        time
        """
        if not self.is_active:
            self.is_active = True
            self.last_updated = self.clock.now()

    def stop(self):
        """
        stop(): function will first process the amount of resources accumulated with a call to
        update() before setting the is_active instance variable to False
        """
        if self.is_active:
            self.update()
            self.is_active = False

    def update(self):
        """
        update(): checks if the current mining operation is active, if it is the amount of
        accumulated resources is updated as the product of the amount of time elapsed and the
        specified generation_rate set at instance creaton.
        """
        current_time = self.clock.now()
        elapsed_time = current_time - self.last_updated

        if self.is_active:
            self.accumulated += elapsed_time * self.generation_rate

        self.last_updated = current_time

    def collect(self, whole=False):
        """
        collect(): used to reset the amount of generated resources after returning the
        amountd that has been generated. The amount that has been generated is determined in the
        update() function. Added whole number functionality for game

        @return (double): the amount of generated resources
        """

        self.update()

        collected = int(self.accumulated) if whole else self.accumulated
        self.accumulated -= collected

        return collected

    def get_status(self):
        self.update()

        return {
            "resource": self.resource_name,
            "active": self.is_active,
            "accumulated": self.accumulated,
            "generation_rate": self.generation_rate,
        }
