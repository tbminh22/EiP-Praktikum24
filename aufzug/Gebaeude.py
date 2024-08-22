import pygame
import random
import time
import json
from Aufzug import Aufzug
from Person import Person


class Gebaeude:
    def __init__(self, num_elevators, num_floors):
        self.aufzuge = []
        self.persons = []
        self.carried = 0
        self.walked = 0
        self.total_wtime = 0
        self.stw = num_floors
        self.anzahl_aufzug = num_elevators
        self.width = 100 * num_elevators + 200
        self.height = 100 * num_floors

    def add_ele(self):
        self.aufzuge.append(Aufzug())

    def add_per(self):
        person = Person(self.stw)
        self.persons.append(person)
        for aufzug in self.aufzuge:
            if aufzug.free_space > 0:
                aufzug.add_person(person)
                break

    def draw(self):
        pygame.init()
        size = self.width, self.height
        screen = pygame.display.set_mode(size)
        clock = pygame.time.Clock()

        with open('config.json', 'r') as config_file:
            config = json.load(config_file)

        runtime = config['runtime']
        simulation_duration = runtime
        start_time = time.time()

        running = True
        while running:
            current_time = time.time()
            elapsed_time = current_time - start_time

            if elapsed_time >= simulation_duration:
                running = False

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            screen.fill((255, 255, 255))

            # Drawing the building and elevators
            pygame.draw.line(screen, (0, 255, 0), (100 * self.anzahl_aufzug, 0), (100 * self.anzahl_aufzug, 100 * self.stw), 2)
            for i in range(self.stw):
                pygame.draw.line(screen, (0, 0, 255), (0, i * 100), (100 * self.anzahl_aufzug + 400, i * 100))
            for i in range(self.anzahl_aufzug):
                pygame.draw.line(screen, (0, 0, 255), (i * 100, 0), (i * 100, 100 * self.stw))

            # Draw elevators and people inside them
            for i, aufzug in enumerate(self.aufzuge):
                if aufzug.size == 'small':
                    pygame.draw.rect(screen, (150, 150, 150), (20 + 100 * i, (aufzug.ak_stw) * 100 + 20, 60, 80))
                elif aufzug.size == 'big':
                    pygame.draw.rect(screen, (150, 150, 150), (10 + 100 * i, (aufzug.ak_stw) * 100 + 20, 80, 80))

                for person in aufzug.persons:
                    pygame.draw.ellipse(screen, person.color, (30 + 100 * i, (aufzug.ak_stw) * 100 + 40, 10, 20))

            # Handle people who are waiting and might take the stairs
            for i, person in enumerate(self.persons):
                if not person.riding:
                    wait_time = current_time - person.wait_start_time
                    if wait_time >= person.max_wtime:
                        # Person decides to take the stairs
                        person.taking_stairs = True
                        person.ak_stw = person.gw_stw  # Move the person directly to their destination
                    if not person.taking_stairs:
                        pygame.draw.ellipse(screen, person.color, (410 + i * 10, (person.ak_stw) * 100 - 20, 10, 20))
                    else:
                        # Draw the person at the destination if they took the stairs
                        pygame.draw.ellipse(screen, person.color, (410 + i * 10, (person.gw_stw) * 100 - 20, 10, 20))

            pygame.display.update()
            clock.tick(10)  # Limit the frame rate to 60 FPS

        pygame.quit()