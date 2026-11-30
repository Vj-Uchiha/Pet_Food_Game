
# Pet Food Collection Game

# Import libraries
import pygame
import random

# Initialize pygame
pygame.init()

# Set screen dimensions
SCREEN_WIDTH = 500
SCREEN_HEIGHT = 400
FONT_SIZE = 30
MOVEMENT_SPEED = 5

# Create game window
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Pet Food Game")

# TODO 1: Load background image
background = pygame.image.load("pet_bg.png")
background_image = pygame.transform.scale(
    background, (SCREEN_WIDTH, SCREEN_HEIGHT)
)

# TODO 2: Create font
font = pygame.font.SysFont("Arial", FONT_SIZE)


# Create Pet class
class Pet(pygame.sprite.Sprite):

    def __init__(self):
        super().__init__()

        # Create brown pet
        self.image = pygame.Surface((50, 50), pygame.SRCALPHA)
        pygame.draw.ellipse(self.image, (139, 69, 19), (5, 10, 40, 35))
        pygame.draw.circle(self.image, (139, 69, 19), (15, 12), 10)
        pygame.draw.circle(self.image, (139, 69, 19), (35, 12), 10)

        # Add eyes
        pygame.draw.circle(self.image, (255, 255, 255), (17, 23), 4)
        pygame.draw.circle(self.image, (255, 255, 255), (33, 23), 4)
        pygame.draw.circle(self.image, (0, 0, 0), (17, 23), 2)
        pygame.draw.circle(self.image, (0, 0, 0), (33, 23), 2)

        # Set starting position
        self.rect = self.image.get_rect()
        self.rect.x = 40
        self.rect.y = 170

    # TODO 3: Move pet and keep it inside screen
    def move(self, x_change, y_change):

        self.rect.x = max(
            0, min(SCREEN_WIDTH - self.rect.width,
                   self.rect.x + x_change)
        )

        self.rect.y = max(
            0, min(SCREEN_HEIGHT - self.rect.height,
                   self.rect.y + y_change)
        )


# Create Food class
class Food(pygame.sprite.Sprite):

    def __init__(self):
        super().__init__()

        # Create orange food
        self.image = pygame.Surface((30, 30), pygame.SRCALPHA)
        pygame.draw.circle(self.image, (255, 140, 0), (15, 15), 13)

        # Place food at a random position
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(200, 450)
        self.rect.y = random.randint(50, 350)


# Create sprites
pet = Pet()
pet_food = Food()

# Add sprites to group
all_sprites = pygame.sprite.Group()
all_sprites.add(pet)
all_sprites.add(pet_food)

# Game variables
food_collected = False
running = True

# Game loop
while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    # TODO 4: Move pet using arrow keys
    if not food_collected:

        keys = pygame.key.get_pressed()

        x_change = (
            keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]
        ) * MOVEMENT_SPEED

        y_change = (
            keys[pygame.K_DOWN] - keys[pygame.K_UP]
        ) * MOVEMENT_SPEED

        pet.move(x_change, y_change)

        # TODO 5: Check collision with food
        if pet.rect.colliderect(pet_food.rect):

            all_sprites.remove(pet_food)
            food_collected = True

    # Draw background
    screen.blit(background_image, (0, 0))

    # Draw pet and food
    all_sprites.draw(screen)

    # TODO 6: Display message after collecting food
    if food_collected:

        message = font.render(
            "Food Collected!", True,
            pygame.Color("black")
        )

        text_x = (SCREEN_WIDTH - message.get_width()) // 2
        text_y = (SCREEN_HEIGHT - message.get_height()) // 2

        screen.blit(message, (text_x, text_y))

    # Update screen
    pygame.display.flip()

    # Control game speed
    pygame.time.Clock().tick(60)

# Quit pygame
pygame.quit()
