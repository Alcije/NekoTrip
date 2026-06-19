class TouchSensor:
    def __init__(self, real_gpio=False):
        self.real_gpio = real_gpio

    def was_petted(self):
        # For now this is simulated. On real hardware, read a capacitive touch pin here.
        return False
