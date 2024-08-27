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
        self.waittime = 0

    def run(self, ak_stw):
        if ak_stw == self.ak_stw:
            self.riding = True
            self.request_elevator = False
        elif ak_stw != self.ak_stw:
            self.request_elevator = True
            while self.request_elevator:
                self.waiting = True
                while self.waiting:
                    time.sleep(1)
                    self.waittime += 1
                    if self.waittime >= self.max_wtime:
                        self.request_elevator = False
                        self.treppe = True
                        return
                    if ak_stw == self.ak_stw:
                        self.riding = True
                        break
        while self.riding:
            if ak_stw == self.gw_stw:
                self.riding = False
                break
            if ak_stw != self.gw_stw:
                self.riding = True