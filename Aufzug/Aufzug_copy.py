import random
import time

class Aufzug:
    def __init__(self, stw):
        sizes = ['big', 'small']
        self.size = random.choice(sizes)

        if self.size == 'small':
            self.ges = 2
            self.max_platz = 5
            self.width = 60
            self.height = 80
        elif self.size == 'big':
            self.ges = 1
            self.max_platz = 10
            self.width = 80
            self.height = 80

        self.stops = []
        self.going_up = True
        self.ak_stw = 0  # Aktuelle Stockwerk
        self.target_stw = 0  # Target floor for smooth movement
        self.persons = []  # List to store persons in the elevator
        self.free_spaces = self.max_platz  # Initialize free spaces
        self.stop_timer = 0
        self.stw = stw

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

        # Move the elevator towards the next floor
        if self.going_up:
            self.ak_stw += 0.015 * self.ges  # Move incrementally for smooth animation
            if self.ak_stw >= self.stw - 1:  # Reached top floor
                self.ak_stw = self.stw - 1
                self.going_up = False
                self.stop_timer = 60  # Stop and wait for 60 frames (~1 second)
        else:
            self.ak_stw -= 0.015 * self.ges
            if self.ak_stw <= 0:  # Reached bottom floor
                self.ak_stw = 0
                self.going_up = True
                self.stop_timer = 60  # Stop and wait for 60 frames (~1 second)

        # Snap to the nearest floor if close enough
        if abs(self.ak_stw - round(self.ak_stw)) < 0.1:
            self.ak_stw = round(self.ak_stw)
            self.stop_timer = 60  # Stop and wait for 60 frames (~1 second)

        # Handle passenger boarding and alighting
        for person in self.persons[:]:  # Iterate over a copy of the list
            self.remove_person(person)

    def has_space(self):
        return self.free_spaces > 0
    

