import random

class Aufzug:
    def __init__(self):
        size = ['small', 'big']
        self.size = random.choice(size)
        self.persons = []  # List of people in the elevator
        self.ak_stw = 0  # Current floor
        self.max_platz = 5 if self.size == 'small' else 10
        self.ges = 2 if self.size == 'small' else 1
        self.stops = []
        self.going_up = True  # Elevator direction
        self.free_space = self.max_platz
        self.target_stw = 0

    def add_person(self, person):
        if len(self.persons) < self.max_platz:
            self.persons.append(person)
            person.riding = True  # Update the person's state to riding
            self.free_space -= 1

    def remove_person(self, person):
        if person in self.persons and person.gw_stw == self.ak_stw:
            self.persons.remove(person)
            person.riding = False  # Update the person's state to not riding
            self.free_space += 1

    def run(self):
        if self.stops:
            if self.going_up:
                self.target_stw = max(self.stops)
            else:
                self.target_stw = min(self.stops)

            # Move elevator
            if self.ak_stw < self.target_stw:
                self.ak_stw += 0.1 * self.ges  # Use the elevator's speed
                self.going_up = True
            elif self.ak_stw > self.target_stw:
                self.ak_stw -= 0.1 * self.ges  # Use the elevator's speed
                self.going_up = False

            if abs(self.ak_stw - self.target_stw) < 0.1:  # Close enough to consider as reached
                self.ak_stw = self.target_stw
                self.stops.remove(self.target_stw)

            # Check if elevator needs to change direction
            if not self.stops:
                self.going_up = not self.going_up

            # Handle passenger boarding and alighting
            for person in self.persons[:]:  # Iterate over a copy of the list
                self.remove_person(person)

    def add_stop(self, person):
        if person.gw_stw not in self.stops:
            self.stops.append(person.gw_stw)

    def remove_stop(self, person):
        if person.gw_stw in self.stops:
            self.stops.remove(person.gw_stw)
