import random
import time

class Person:
    def __init__(self, num_floors):
        self.ak_stw = random.randint(0, num_floors - 1)  # Current floor
        self.gw_stw = random.randint(0, num_floors - 1)  # Goal floor
        while self.ak_stw == self.gw_stw:  # Ensure they aren't the same
            self.gw_stw = random.randint(0, num_floors - 1)
        self.wait_start_time = time.time()
        self.max_wtime = random.randint(5, 20)  # Max wait time before taking stairs
        self.color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))  # Random color
        self.riding = False
        self.taking_stairs = False
