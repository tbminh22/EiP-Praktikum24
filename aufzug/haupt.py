import pygame
import time
import json
from Gebaeude import Gebaeude

# Initialize Pygame
pygame.init()

# Load configuration from config.json
with open('config.json', 'r') as config_file:
    config = json.load(config_file)

num_floors = config['floors']
num_elevators = config['elevators']

# Create a building with a given number of floors and elevators
building = Gebaeude(num_elevators, num_floors)

# Add elevators to the building
building.add_ele()

# Main loop for the simulation
running = True
clock = pygame.time.Clock()
spawn_interval = 5  # Time interval in seconds to spawn new people
last_spawn_time = time.time()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    for i in range(10):
        building.add_per()

    # Run the elevators
    for aufzug in building.aufzuge:
        aufzug.run()

    # Draw the current state of the building
    building.draw()

print(f"People who rode the elevators: {building.carried}")
print(f"People who took the stairs: {building.walked}")
print(f"Total number of people: {building.carried + building.walked}")
pygame.quit()