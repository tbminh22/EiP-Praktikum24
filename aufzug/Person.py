import time
import random

class Person:
    def __init__(self, stw):
        self.ak_stw = random.randint(0, stw)  # Current floor (Actual Standing Floor)
        self.gw_stw = random.randint(0, stw)# Desired floor (Goal Standing Floor)
        if self.gw_stw == self.ak_stw:
            self.gw_stw = random.randint(0, stw)
        self.color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))  # Color of the person
        self.riding = False  # Whether the person is in the elevator
        self.wait_start_time = time.time()  # Time when the person starts waiting
        self.taking_stairs = False  # Whether the person has decided to take the stairs
        self.max_wtime = 10  # Maximum waiting time before taking the stairs
