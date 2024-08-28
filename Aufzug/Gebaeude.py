import pygame
import random
import time
import json
from Aufzug import Aufzug
from Person import Person

# Load configuration from config.json
with open('config.json', 'r') as config_file:
    config = json.load(config_file)

runtime = config['runtime']
big_elevator_proportion = config['big_elevator_proportion']


class Gebaeude:
    def __init__(self, anzahl_aufzug, stw):
        self.anzahl_aufzug = anzahl_aufzug
        self.stw = stw
        self.width = 100 * self.anzahl_aufzug + 200
        self.height = 100 * self.stw
        self.aufzuge = []
        self.persons = []
        self.person_count = 0
        self.carried = 0
        self.walked = 0
        self.total_wtime = 0
        self.num_big_elevators = int(self.anzahl_aufzug * big_elevator_proportion)
        self.num_small_elevators = self.anzahl_aufzug - self.num_big_elevators
        self.genervt = []
        self.delay = 120

    # Add elevators to the building
    def add_ele(self):
        for _ in range(self.num_big_elevators):
            self.aufzuge.append(Aufzug(self.stw, size='big'))
        for _ in range(self.num_small_elevators):
            self.aufzuge.append(Aufzug(self.stw, size='small'))

    # Add people to the building
    def add_per(self):
        self.persons.append(Person(self.stw))

    # Assign people to elevators based on their starting floor
    def assign_people_to_elevators(self):
        for person in self.persons:
            if not person.riding:
                for aufzug in self.aufzuge:
                    if aufzug.ak_stw == person.ak_stw:
                        if aufzug.has_space():
                            aufzug.add_person(person)
                            self.persons.remove(person)
                            person.wait_time = time.time() - person.wait_start_time  # Calculate wait time
                            self.total_wtime += person.wait_time
                            self.carried += 1
                            break

    #Draw function
    def draw(self):
        size = self.width, self.height
        screen = pygame.display.set_mode(size)
        clock = pygame.time.Clock()

        # Set the runtime duration (in seconds)
        simulation_duration = runtime
        start_time = time.time()

        #Main loop
        running = True
        while running:
            current_time = time.time()
            elapsed_time = current_time - start_time

            if elapsed_time >= simulation_duration:
                running = False  # Stop the simulation after the set duration

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            # Update the state of the elevators
            for aufzug in self.aufzuge:
                aufzug.run(self.persons)  # Update the elevator's position
            self.assign_people_to_elevators()  # Assign people to elevators as they move

            x = random.random()
            if x < 0.1:
                self.add_per()

            screen.fill((255, 255, 255))

            #Draw the building layout
            pygame.draw.line(screen, (0, 255, 0), (100 * self.anzahl_aufzug, 0), (100 * self.anzahl_aufzug, 100 * self.stw), 2)
            for i in range(self.stw):
                pygame.draw.line(screen, (0, 0, 255), (0, i * 100), (100 * self.anzahl_aufzug + 400, i * 100))
            for i in range(self.anzahl_aufzug):
                pygame.draw.line(screen, (0, 0, 255), (i * 100, 0), (i * 100, 100 * self.stw))

            # Draw the elevators and people
            for i, aufzug in enumerate(self.aufzuge):
                if aufzug.size == 'small':
                    pygame.draw.rect(screen, (150, 150, 150), (20 + 100 * i, (aufzug.ak_stw) * 100 + 20, 60, 80))
                elif aufzug.size == 'big':
                    pygame.draw.rect(screen, (150, 150, 150), (10 + 100 * i, (aufzug.ak_stw) * 100 + 20, 80, 80))

                person_spacing = 15  # Space between people
                if aufzug.size == 'small':
                    person_spacing = 15  # Adjust spacing for small elevators
                    for index, person in enumerate(aufzug.persons):
                        person_y = (aufzug.ak_stw) * 100 + 20 + (person_spacing * index)
                        person_rect = (20 + 100 * i, person_y, 10, 20)
                        pygame.draw.ellipse(screen, person.color, person_rect)
                
                elif aufzug.size == 'big':
                    # Determine number of columns and rows
                    num_columns = 2
                    person_width = 10
                    person_height = 20
                    person_spacing_x = 15  # Space between columns
                    person_spacing_y = -5  # Space between rows
        
                    # Calculate positions in two columns
                    for index, person in enumerate(aufzug.persons):
                        column = index % num_columns
                        row = index // num_columns
                        person_x = 10 + 100 * i + column * (person_width + person_spacing_x)
                        person_y = (aufzug.ak_stw) * 100 + 20 + row * (person_height + person_spacing_y)
                        person_rect = (person_x, person_y, person_width, person_height)
                        pygame.draw.ellipse(screen, person.color, person_rect)

            # Handle people who are waiting and might take the stairs
            for i, person in enumerate(self.persons):
                if not person.riding:
                    wait_time = current_time - person.wait_start_time
                    if wait_time >= person.max_wtime:
                        self.genervt.append(person)
                        self.persons.remove(person)
                        self.total_wtime += person.max_wtime
                        self.walked += 1
                    if not person.treppe:
                        pygame.draw.ellipse(screen, person.color, (100 * self.anzahl_aufzug + 20 + 10*i, (person.ak_stw+1) * 100 - 20, 10, 20))

            for i, person in enumerate(self.genervt):
                if person.disappear_time < self.delay:    
                    person.disappear_time += 1
                    pygame.draw.ellipse(screen, (255,0,0), (100 * self.anzahl_aufzug + 20 + 10*i, (person.ak_stw+1) * 100 - 20, 10, 20))
                else:
                    self.genervt.remove(person)

            clock.tick(60)
            pygame.display.update()


        print(f"Total people: {self.carried + self.walked}")
        print(f"People who rode the elevators: {self.carried}")
        print(f"People who took the stairs: {self.walked}")
        print(f"Average waiting time: {round((self.total_wtime / (self.carried + self.walked)), 2)} seconds")

        pygame.quit()
