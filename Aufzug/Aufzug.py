import random

class Aufzug:
    def __init__(self, total_floors, size = None):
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
        self.total_floors = total_floors  # Total floors in the building
        self.unload_delay = 0  # Delay to simulate unloading time
        self.load_delay = 0  # Delay to simulate loading time

    def run(self, people):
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
        if abs(self.ak_stw - round(self.ak_stw)) < 0.01:
            self.ak_stw = round(self.ak_stw)  # Align to the floor

        needs_to_stop = any(person.ak_stw == self.ak_stw for person in people if not person.riding) or any(person.gw_stw == self.ak_stw for person in self.persons)
        
        if needs_to_stop:
            self.stop_timer = 60
            
        for person in self.persons[:]:
            self.remove_person(person)


    def add_person(self, person):
        self.persons.append(person)
        person.riding = True
        self.free_spaces -= 1

    def remove_person(self, person):
        if person.gw_stw == self.ak_stw:
            self.persons.remove(person)
            person.riding = False
            self.free_spaces += 1

    def has_space(self):
        return self.free_spaces > 0



