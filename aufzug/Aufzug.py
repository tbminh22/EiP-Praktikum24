import time
import random

class Aufzug:
    def __init__(self):
        self.size = random.choice(['small', 'large'])
        self.persons = []  # List of people in the elevator
        self.ak_stw = 0  # Current floor
        self.max_platz = 5 if self.size == 'small' else 10
        self.ges = 2 if self.size == 'small' else 1
        self.stops = []
        self.going_up = True  # Elevator direction
        self.free_space = self.max_platz

    def add_person(self, person):
        if len(self.persons) < self.max_platz:
            self.persons.append(person)
            person.riding = True  # Update the person's state to riding
            self.free_space -= 1

    def remove_person(self, person):
        if person in self.persons:
            self.persons.remove(person)
            person.riding = False  # Update the person's state to not riding
            self.free_space += 1

    def run(self):
        while True:
            if self.stops:
                if self.going_up:
                    dest = max(self.stops)
                else:
                    dest = min(self.stops)
                if self.ak_stw < dest:
                    self.ak_stw += 0.1*self.ges
                    self.going_up = True
                    time.sleep(1)
                elif self.ak_stw > dest:
                    self.ak_stw -= 0.1*self.ges
                    self.going_up = False
                    time.sleep(1)

    def add_stop(self, person):
        self.stops.append(person.gw_stw)

    def remove_stop(self, person):
        self.stops.remove(person.gw_stw)