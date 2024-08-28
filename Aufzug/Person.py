import random
import time

class Person:
    def __init__(self, max_floors):
        x = random.random()
        if x < 0.2:
            self.ak_stw = 0
        else:
            self.ak_stw = random.randint(1, max_floors-1)  # Starting floor
        self.gw_stw = random.randint(0, max_floors-1)  # Target floor
        while self.ak_stw == self.gw_stw:  # Ensure they don't start and end on the same floor
            self.gw_stw = random.randint(0, max_floors-1)
        self.riding = False
        self.color = (0,255,0)
        self.wait_start_time = time.time()
        self.max_wtime = 5
        self.treppe = False
        self.waittime = 0
        self.disappear_time = 0
