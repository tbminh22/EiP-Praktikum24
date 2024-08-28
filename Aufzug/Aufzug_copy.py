import random
import time

class Aufzug:
    def __init__(self, stw, size = None):
        sizes = ['big', 'small']
        if size is None:
            self.size = random.choice(sizes)
        else:
            self.size = size
        if self.size == 'small':
            self.ges = 0.1
            self.max_platz = 5
            self.width = 60
            self.height = 80
        elif self.size == 'big':
            self.ges = 0.05
            self.max_platz = 10
            self.width = 80
            self.height = 80

        self.stops = []
        self.going_up = True
        self.ak_stw = 0  # Current floor (Aktuelle Stockwerk)
        self.stop_timer = 60  # Timer to simulate stop duration
        self.persons = []  # List to store persons in the elevator
        self.free_spaces = self.max_platz  # Initialize free spaces
        self.total_floors = stw  # Total floors in the building
        self.unload_delay = 0  # Delay to simulate unloading time
        self.load_delay = 0  # Delay to simulate loading time
        self.state = "loading"  # Initial state of the elevator

    def add_person(self, person):
        if len(self.persons) < self.max_platz:
            self.persons.append(person)
            person.riding = True  # Mark the person as riding the elevator
            self.free_spaces -= 1  # Decrease free spaces when a person enters

    def remove_person(self, person):
        if person.gw_stw == self.ak_stw:  # Check if the current floor is the destination floor
            self.persons.remove(person)
            person.riding = False  # Mark the person as no longer riding
            self.free_spaces += 1  # Increase free spaces when a person exits

    def run(self):
        if self.stop_timer > 0:
            self.stop_timer -= 1
            return

        if self.state == "moving":
            # Move the elevator by one floor
            if self.going_up:
                self.ak_stw += 0.25 * self.ges
                if self.ak_stw >= self.total_floors - 1:
                    self.ak_stw = self.total_floors - 1
                    self.going_up = False
            else:
                self.ak_stw -= 0.25 * self.ges
                if self.ak_stw <= 0:
                    self.ak_stw = 0
                    self.going_up = True

            # Check if elevator needs to stop at the current floor
            if round(self.ak_stw) in self.stops:
                self.ak_stw = round(self.ak_stw)  # Align to the nearest floor
                self.stop_timer = 60  # Stop for 60 frames
                self.unload_delay = 30  # Delay of 30 frames before people start getting off
                self.state = "unloading"  # Transition to unloading state
                return

        elif self.state == "unloading":
            if self.unload_delay > 0:
                self.unload_delay -= 1
                return

            # Remove people who need to get off after the unload delay
            for person in self.persons[:]:
                if person.gw_stw == self.ak_stw:
                    self.remove_person(person)

            # After unloading, start the load delay
            self.load_delay = 30  # Delay of 30 frames before people start getting on
            self.state = "loading"  # Transition to loading state

        elif self.state == "loading":
            if self.load_delay > 0:
                self.load_delay -= 1
                return

            # After loading, return to moving state
            self.state = "moving"

            # Remove the stop if it was meant for this floor
            if self.ak_stw in self.stops:
                self.stops.remove(self.ak_stw)

    def has_space(self):
        return self.free_spaces > 0
    

