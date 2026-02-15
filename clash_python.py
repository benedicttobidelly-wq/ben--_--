import pygame

# Initialize pygame
pygame.init()

# Create a window
screen = pygame.display.set_mode((800, 600))

# Function to handle keyboard events
def handle_keyboard_events(event):
    if event.type == pygame.KEYDOWN:
        print(f"Key down: {pygame.key.name(event.key)}")  # Debug output for key down
    elif event.type == pygame.KEYUP:
        print(f"Key up: {pygame.key.name(event.key)}")    # Debug output for key up

# Main loop
running = True
def run_game():
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            handle_keyboard_events(event)

        # Update the display
        pygame.display.flip()

    pygame.quit()

if __name__ == '__main__':
    run_game()