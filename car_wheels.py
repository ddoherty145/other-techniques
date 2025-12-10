# Kami Bigdely
# Move Field

class Car:
    def __init__(self, engine, wheels, cabin, fuel_tank):
        self.engine = engine
        self.wheels = wheels
        # Set wheels' car reference into each wheel.
        for w in wheels:
            w.set_car(self)
        self.cabin = cabin
        self.fuel_tank = fuel_tank


class Wheel:
    def __init__(self, wheel_location=None, tpms=None, car=None):
        self.wheel_location = wheel_location
        self.tpms = tpms
        self.car = car

    def install_tire(self):
        print('remove old tube.')
        if self.tpms:
            print('cleaned tpms: ',
                  self.tpms.get_serial_number(),
                  '.')
        print('installed new tube.')

    def read_tire_pressure(self):
        if self.tpms:
            return self.tpms.get_pressure()
        return None

    def set_car(self, car):
        self.car = car

    def set_tpms(self, tpms):
        self.tpms = tpms


class Tpms:
    """Tire Pressure Monitoring System."""
    def __init__(self, serial_number):
        self.serial_number = serial_number
        self.sensor_transmit_range = 300  # [feet]
        self.sensor_pressure_range = (8, 300)  # [PSI]
        self.battery_life = 6  # [year]

    def get_pressure(self):
        return 3

    def get_serial_number(self):
        return self.serial_number


class Engine:
    def __init__(self):
        pass


class FuelTank:
    def __init__(self):
        pass


class Cabin:
    def __init__(self):
        pass


engine = Engine()
cabin = Cabin()
fuel_tank = FuelTank()

# Create TPMS for each wheel
tpms_di = {
    'front-right': Tpms(983408543),
    'front-left': Tpms(4343083),
    'back-right': Tpms(23654835),
    'back-left': Tpms(3498857)
}

# Create wheels with their respective TPMS
wheels = [
    Wheel('front-right', tpms_di['front-right']),
    Wheel('front-left', tpms_di['front-left']),
    Wheel('back-right', tpms_di['back-right']),
    Wheel('back-left', tpms_di['back-left'])
]

my_car = Car(engine, wheels, cabin, fuel_tank)

