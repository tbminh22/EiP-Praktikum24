import random
import time

class Aufzug:
    def __init__(self, total_floors):
        sizes = ['big', 'small']
        self.size = random.choice(sizes)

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
        self.stop_timer = 0  # Timer to simulate stop duration
        self.persons = []  # List to store persons in the elevator
        self.free_spaces = self.max_platz  # Initialize free spaces
        self.total_floors = total_floors  # Total floors in the building

    def run(self):
        if self.stop_timer > 0:
            self.stop_timer -= 1
            return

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

        # Stop at each floor for a defined period
        if self.ak_stw in self.stops or abs(self.ak_stw - round(self.ak_stw)) < 0.01:
            self.ak_stw = round(self.ak_stw)  # Align to the floor
            self.stop_timer = 120  # Pause at the floor for 180 ticks (3 seconds)

        # Remove people who need to get off
        for person in self.persons[:]:
            self.remove_person(person)

        # Ensure the stop is recorded if it was meant for this floor
        if self.ak_stw in self.stops:
            self.stops.remove(self.ak_stw)


    def add_person(self, person):
        if len(self.persons) < self.max_platz:
            self.persons.append(person)
            person.riding = True
            self.free_spaces -= 1

    def remove_person(self, person):
        if person.gw_stw == self.ak_stw:
            self.persons.remove(person)
            person.riding = False
            self.free_spaces += 1

    def add_stop(self, person):
        if person.gw_stw not in self.stops:
            self.stops.append(person.gw_stw)

    def has_space(self):
        return self.free_spaces > 0





