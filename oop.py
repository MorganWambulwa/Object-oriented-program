# Base class: Gadget
class Gadget:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def turn_on(self):
        print(f"{self.brand} {self.model} is turning on...")

# Subclass: Smartphone (demonstrates inheritance and encapsulation)
class Smartphone(Gadget):
    def __init__(self, brand, model, storage, battery_level):
        super().__init__(brand, model)
        self.storage = storage
        self.__battery_level = battery_level  # private attribute

    def make_call(self, contact):
        print(f"Calling {contact} from {self.brand} {self.model}...")

    def install_app(self, app_name):
        print(f"Installing {app_name} on {self.brand} {self.model}...")

    def check_battery(self):
        print(f"{self.brand} {self.model} battery level: {self.__battery_level}%")

    def charge(self, hours):
        self.__battery_level += hours * 10
        if self.__battery_level > 100:
            self.__battery_level = 100
        print(f"{self.brand} {self.model} charged for {hours} hours. Battery now at {self.__battery_level}%")

# Example objects
phone1 = Smartphone("Galaxy", "S21", "256GB", 60)
phone2 = Smartphone("Pixel", "7", "128GB", 40)

phone1.turn_on()
phone1.make_call("Alice")
phone1.install_app("WhatsApp")
phone1.check_battery()
phone1.charge(3)

phone2.turn_on()
phone2.make_call("Bob")
phone2.install_app("Spotify")
phone2.check_battery()
phone2.charge(5)