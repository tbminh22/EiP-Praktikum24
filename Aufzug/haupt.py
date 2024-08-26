import pygame
import time
import json
from Gebaeude import Gebaeude

# Initialize Pygame
pygame.init()

# Load configuration from config.json
with open('config.json', 'r') as config_file:
    config = json.load(config_file)

num_floors = config['num_floors']
num_elevators = config['num_elevators']

# Create a building with a given number of floors and elevators
building = Gebaeude(num_elevators, num_floors)

# Add elevators to the building
for i in range(num_elevators):     
    building.add_ele()

# Main loop for the simulation
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Add people to the building
    for i in range(10):
        building.add_per()

    # Run the elevators
    for aufzug in building.aufzuge:
        aufzug.run()

    # Draw the current state of the building
    building.draw()

pygame.quit()