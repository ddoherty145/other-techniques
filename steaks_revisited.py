# by Kami Bigdely
# Extract class

WELL_DONE = 3000
MEDIUM = 2500
COOKED_CONSTANT = 0.05


class Steak:
    """Represents a steak being cooked with its cooking parameters."""
    def __init__(self, time, temperature, pressure, desired_state):
        self.time = time  # [min]
        self.temperature = temperature  # [celcius]
        self.pressure = pressure  # [psi]
        self.desired_state = desired_state

    def get_cooking_progress(self):
        """Calculate the cooking progress based on time, temperature, and pressure."""
        return self.time * self.temperature * self.pressure * COOKED_CONSTANT

    def is_well_done(self):
        """Check if the steak is well-done."""
        return (self.desired_state == 'well-done' and
                self.get_cooking_progress() >= WELL_DONE)

    def is_medium(self):
        """Check if the steak is medium."""
        return (self.desired_state == 'medium' and
                self.get_cooking_progress() >= MEDIUM)

    def is_cooking_criteria_satisfied(self):
        """Check if cooking criteria is satisfied."""
        return self.is_well_done() or self.is_medium()

    def check_status(self):
        """Check and print the cooking status."""
        if self.is_cooking_criteria_satisfied():
            print('cooking is done.')
        else:
            print('ongoing cooking.')


# Create a steak instance
steak = Steak(time=30, temperature=103, pressure=20, desired_state='well-done')
steak.check_status()