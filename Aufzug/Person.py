import random
import time

class Person:
    def __init__(self, max_floors):
        if random.random() < 0.3:
            self.ak_stw = 0
        else:
            self.ak_stw = random.randint(0, max_floors-1)  # Starting floor
        self.gw_stw = random.randint(0, max_floors-1)  # Target floor
        while self.ak_stw == self.gw_stw:  # Ensure they don't start and end on the same floor
            self.gw_stw = random.randint(0, max_floors - 1)
        self.riding = False
        self.color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
        self.wait_start_time = time.time()
        self.max_wtime = 10
        self.treppe = False