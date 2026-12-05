"""Pygame entry point for the 2D solar system view."""


PLANETS = (
    ("Mercury", 48, 4, (175, 175, 175)),
    ("Venus", 78, 7, (225, 185, 115)),
    ("Earth", 112, 8, (75, 145, 245)),
    ("Mars", 148, 6, (220, 90, 65)),
    ("Jupiter", 190, 15, (215, 165, 115)),
    ("Saturn", 232, 13, (225, 205, 150)),
    ("Uranus", 270, 10, (130, 205, 210)),
    ("Neptune", 305, 10, (75, 115, 235)),
)


def run() -> None:
    """Open the Pygame window and return when it is closed."""
    import math

    import pygame

    pygame.init()
    try:
        screen = pygame.display.set_mode((1000, 700))
        pygame.display.set_caption("Solar System — 2D")
        clock = pygame.time.Clock()
        label_font = pygame.font.Font(None, 20)
        center = (500, 350)
        running = True

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            screen.fill((10, 14, 30))
            for index, (name, orbit_radius, planet_radius, planet_color) in enumerate(PLANETS):
                pygame.draw.circle(screen, (48, 58, 82), center, orbit_radius, 1)
                angle = index * 0.72
                x = center[0] + math.cos(angle) * orbit_radius
                y = center[1] + math.sin(angle) * orbit_radius
                pygame.draw.circle(
                    screen,
                    planet_color,
                    (round(x), round(y)),
                    planet_radius,
                )
                label = label_font.render(name, True, (205, 210, 225))
                screen.blit(label, (round(x) + planet_radius + 4, round(y) - 8))

            pygame.draw.circle(screen, (255, 190, 55), center, 25)
            pygame.display.flip()
            clock.tick(60)
    finally:
        pygame.quit()
