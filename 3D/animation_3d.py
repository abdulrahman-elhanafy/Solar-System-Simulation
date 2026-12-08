import math
import random
import pygame

from Data.planet_information import PLANETS_DATA

WIDTH, HEIGHT = 1280, 800
screen = None
TITLE_FONT = None
FONT = None
SMALL_FONT = None
INFO_FONT = None

BACKGROUND = (3, 5, 18)
WHITE = (235, 240, 255)
MUTED = (155, 174, 205)
PANEL_COLOR = (9, 16, 36)

PLANETS = [
    ("Mercury", 75, 5, (160, 153, 143), 1.60),
    ("Venus", 112, 9, (218, 174, 105), 1.17),
    ("Earth", 154, 10, (55, 112, 230), 1.00),
    ("Mars", 195, 8, (205, 78, 48), 0.80),
    ("Jupiter", 255, 22, (202, 158, 116), 0.43),
    ("Saturn", 315, 18, (220, 198, 145), 0.32),
    ("Uranus", 370, 14, (112, 205, 210), 0.23),
    ("Neptune", 425, 14, (65, 100, 220), 0.17),
]

for planet in PLANETS:
    if planet[0] not in PLANETS_DATA:
        raise ValueError(f"Missing information for {planet[0]} in PLANETS_DATA")

stars = []

yaw, pitch, zoom = 0.0, 0.30, 1.0
elapsed = 0.0
speed = 1.0
paused = False
dragging = False
show_labels = True
show_info = True
selected_planet = None

reset_active = False
saved_camera = None

def rotate(x, y, z):
    """Rotate a 3D point according to the current camera angles."""
    cy, sy = math.cos(yaw), math.sin(yaw)
    x, z = x * cy - z * sy, x * sy + z * cy

    cp, sp = math.cos(pitch), math.sin(pitch)
    return x, y * cp - z * sp, y * sp + z * cp


def project(x, y, z):
    """Convert a 3D point into 2D screen coordinates."""
    x, y, z = rotate(x, y, z)
    depth = 900 + z
    if depth < 80:
        return None

    factor = 900 / depth * zoom
    return int(WIDTH / 2 + x * factor), int(HEIGHT / 2 - y * factor), factor


def draw_orbit(radius):
    points = []
    for index in range(181):
        angle = math.tau * index / 180
        point = project(
            math.cos(angle) * radius,
            0,
            math.sin(angle) * radius
        )
        if point:
            points.append((point[0], point[1]))

    if len(points) > 1:
        pygame.draw.lines(screen, (37, 48, 75), False, points, 1)


def draw_sphere(x, y, radius, rgb):
    """Draw a shaded planet-like sphere."""
    radius = max(2, int(radius))
    dark = tuple(int(channel * 0.40) for channel in rgb)
    mid = tuple(min(255, int(channel * 0.78)) for channel in rgb)
    bright = tuple(min(255, int(channel * 1.4)) for channel in rgb)

    pygame.draw.circle(screen, dark, (x, y), radius)
    if radius > 3:
        pygame.draw.circle(
            screen, mid,
            (x - radius // 5, y - radius // 6),
            max(1, int(radius * 0.82))
        )
        pygame.draw.circle(
            screen, rgb,
            (x - radius // 4, y - radius // 4),
            max(1, int(radius * 0.65))
        )
        pygame.draw.circle(
            screen, bright,
            (x - radius // 3, y - radius // 3),
            max(1, int(radius * 0.18))
        )


def draw_rotation_marker(x, y, radius, phase):
    """A small moving surface mark gives a visible axial-spin effect."""
    if radius < 6:
        return

    marker_x = x + int(math.cos(phase) * radius * 0.48)
    marker_y = y + int(math.sin(phase) * radius * 0.22)
    pygame.draw.circle(screen, (30, 35, 55), (marker_x, marker_y), max(1, radius // 7))


def draw_sun(t):
    pulse = 1 + 0.035 * math.sin(t * 2.2)

    for radius, alpha in ((85, 12), (68, 18), (52, 25)):
        glow = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
        pygame.draw.circle(glow, (255, 142, 30, alpha), (radius, radius), radius)
        screen.blit(glow, (WIDTH // 2 - radius, HEIGHT // 2 - radius))

    pygame.draw.circle(
        screen, (240, 105, 20),
        (WIDTH // 2, HEIGHT // 2), int(36 * pulse)
    )
    pygame.draw.circle(
        screen, (255, 164, 42),
        (WIDTH // 2 - 2, HEIGHT // 2 - 2), int(33 * pulse)
    )
    pygame.draw.circle(
        screen, (255, 225, 140),
        (WIDTH // 2 - 10, HEIGHT // 2 - 10), 9
    )


def draw_text(message, x, y, color=MUTED, font=SMALL_FONT):
    screen.blit(font.render(message, True, color), (x, y))

def draw_planet_labels(positions):
    placed_labels = []

    offsets = [
        (1, -1), (1, 1), (-1, -1), (-1, 1),
        (0, -1), (0, 1), (1, 0), (-1, 0)
    ]

    for item in positions:
        name = item["name"]
        x = item["x"]
        y = item["y"]
        radius = item["radius"]

        label = SMALL_FONT.render(name, True, (220, 230, 250))
        w, h = label.get_size()

        candidates = []

        for dx, dy in offsets:
            distance = radius + 10
            lx = x + dx * distance
            ly = y + dy * distance - h // 2

            rect = pygame.Rect(lx, ly, w, h)

            if rect.left < 5 or rect.right > WIDTH - 5:
                continue
            if rect.top < 5 or rect.bottom > HEIGHT - 5:
                continue

            overlap = sum(
                rect.colliderect(old.inflate(8, 5))
                for old in placed_labels
            )

            candidates.append((overlap, rect, lx, ly))

        if candidates:
            candidates.sort(key=lambda c: c[0])
            _, rect, lx, ly = candidates[0]

            bg = rect.inflate(8, 5)
            background = pygame.Surface(bg.size, pygame.SRCALPHA)
            background.fill((3, 8, 22, 175))
            screen.blit(background, bg.topleft)

            screen.blit(label, (lx, ly))
            placed_labels.append(rect)

def wrap_text(message, font, max_width):
    """Wrap long descriptions so they fit inside the information panel."""
    words = message.split()
    lines = []
    current = ""

    for word in words:
        candidate = word if not current else current + " " + word
        if font.size(candidate)[0] <= max_width:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word

    if current:
        lines.append(current)

    return lines


def get_planet_positions():
    """Calculate each planet's current position on the screen."""
    positions = []

    for index, planet in enumerate(PLANETS):
        name, orbit_radius, planet_radius, rgb, orbit_speed = planet
        angle = elapsed * orbit_speed + index * 0.42

        world_x = math.cos(angle) * orbit_radius
        world_z = math.sin(angle) * orbit_radius
        depth = rotate(world_x, 0, world_z)[2]
        projected = project(world_x, 0, world_z)

        if projected:
            x, y, factor = projected
            screen_radius = max(3, int(planet_radius * factor))
            positions.append({
                "depth": depth,
                "name": name,
                "x": x,
                "y": y,
                "radius": screen_radius,
                "world_x": world_x,
                "world_z": world_z,
                "color": rgb,
            })

    positions.sort(key=lambda item: item["depth"], reverse=True)
    return positions


def find_clicked_planet(mouse_position, positions):
    mx, my = mouse_position

    closest_planet = None
    closest_distance = float("inf")

    for item in positions:
        distance = math.hypot(
            mx - item["x"],
            my - item["y"]
        )

        hit_radius = max(item["radius"] + 15, 20)

        if distance <= hit_radius and distance < closest_distance:
            closest_distance = distance
            closest_planet = item["name"]

    return closest_planet


def draw_planet_info(planet_name):
    if not planet_name or not show_info:
        return

    info = PLANETS_DATA.get(planet_name)
    if not info:
        return

    panel = pygame.Rect(20, 105, 395, 420)
    pygame.draw.rect(screen, PANEL_COLOR, panel, border_radius=14)
    pygame.draw.rect(screen, (105, 130, 175), panel, 2, border_radius=14)

    title_color = info.get("color", (220, 225, 240))
    title = TITLE_FONT.render(info["name"], True, title_color)
    screen.blit(title, (40, 119))

    close_rect = pygame.Rect(panel.right - 38, panel.top + 10, 26, 26)
    pygame.draw.rect(screen, (65, 78, 105), close_rect, border_radius=6)
    close_label = SMALL_FONT.render("X", True, WHITE)
    screen.blit(close_label, close_label.get_rect(center=close_rect.center))

    information = [
        f"Type: {info['type']}",
        f"Distance from Sun: {info['distance_from_sun']}",
        f"Diameter: {info['diameter']}",
        f"Orbital Period: {info['orbital_period']}",
        f"Rotation Period: {info['rotation_period']}",
        f"Number of Moons: {info['number_of_moons']}",
        f"Temperature: {info['temperature']}",
    ]

    y = 160
    for line in information:
        screen.blit(INFO_FONT.render(line, True, WHITE), (40, y))
        y += 30

    pygame.draw.line(screen, (65, 82, 115), (40, y + 3), (395, y + 3), 1)
    y += 17

    for line in wrap_text(info["description"], INFO_FONT, 350):
        screen.blit(INFO_FONT.render(line, True, (195, 205, 225)), (40, y))
        y += 22


def draw_controls_panel():
    panel = pygame.Surface((300, 190), pygame.SRCALPHA)
    panel.fill((8, 13, 32, 205))
    screen.blit(panel, (WIDTH - 320, 18))

    controls = [
        "LEFT DRAG : Rotate view",
        "MOUSE WHEEL / +/- : Zoom",
        "SPACE : Pause / Resume",
        "UP / DOWN : Change speed",
        "L : Show / hide planet names",
        "R : Reset / restore camera",
        "I : Show / hide info panel",
        "ESC : Exit",
    ]

    for index, line in enumerate(controls):
        draw_text(line, WIDTH - 308, 28 + index * 21, (195, 207, 230))

def run() -> None:
    global screen, TITLE_FONT, FONT, SMALL_FONT, INFO_FONT, stars
    global yaw, pitch, zoom, elapsed, speed, paused, dragging
    global show_labels, show_info, selected_planet, reset_active, saved_camera

    try:
        pygame.init()
        screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("3D Solar System")
        clock = pygame.time.Clock()

        TITLE_FONT = pygame.font.SysFont("Arial", 27, bold=True)
        FONT = pygame.font.SysFont("Arial", 18)
        SMALL_FONT = pygame.font.SysFont("Arial", 14)
        INFO_FONT = pygame.font.SysFont("Arial", 16)
        draw_text.__defaults__ = (MUTED, SMALL_FONT)

        random.seed(12)
        stars = [
            (
                random.randrange(WIDTH),
                random.randrange(HEIGHT),
                random.choice((1, 1, 1, 2)),
                random.randint(90, 220),
                random.random() * math.tau,
            )
            for _ in range(300)
        ]

        yaw, pitch, zoom = 0.0, 0.30, 1.0
        elapsed = 0.0
        speed = 1.0
        paused = False
        dragging = False
        show_labels = True
        show_info = True
        selected_planet = None
        reset_active = False
        saved_camera = None

    running = True

    while running:
        dt = clock.tick(60) / 1000.0

        if not paused:
            elapsed += dt * speed

        planet_positions = get_planet_positions()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_SPACE:
                    paused = not paused
                elif event.key == pygame.K_UP:
                    speed = min(8.0, speed + 0.25)
                elif event.key == pygame.K_DOWN:
                    speed = max(0.0, speed - 0.25)
                elif event.key in (pygame.K_EQUALS, pygame.K_PLUS, pygame.K_KP_PLUS):
                    zoom = min(1.8, zoom + 0.1)
                elif event.key in (pygame.K_MINUS, pygame.K_KP_MINUS):
                    zoom = max(0.55, zoom - 0.1)
                elif event.key == pygame.K_l:
                    show_labels = not show_labels
                elif event.key == pygame.K_i:
                    show_info = not show_info
                elif event.key == pygame.K_r:
                    print("R KEY PRESSED")

                    if not reset_active:
                        saved_camera = (yaw, pitch, zoom)
                        yaw, pitch, zoom = 0.0, 0.30, 1.0
                        reset_active = True
                        print("CAMERA RESET")

                    else:
                        yaw, pitch, zoom = saved_camera
                        reset_active = False
                        saved_camera = None
                        print("CAMERA RESTORED")

            elif event.type == pygame.MOUSEBUTTONDOWN:

                if event.button == 1:

                    close_rect = pygame.Rect(377, 115, 26, 26)

                    if selected_planet and show_info and close_rect.collidepoint(event.pos):
                        selected_planet = None

                    else:
                        clicked = find_clicked_planet(
                            event.pos,
                            planet_positions
                        )

                        if clicked:
                            selected_planet = clicked
                            print("Selected:", clicked)

                    dragging = True

                elif event.button == 4:
                    zoom = min(1.8, zoom + 0.08)

                elif event.button == 5:
                    zoom = max(0.55, zoom - 0.08)

            elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                dragging = False

            elif event.type == pygame.MOUSEMOTION and dragging:
                yaw += event.rel[0] * 0.006
                pitch = max(-0.65, min(1.0, pitch + event.rel[1] * 0.004))

        screen.fill(BACKGROUND)

        for x, y, radius, brightness, phase in stars:
            value = int(brightness * (0.72 + 0.28 * math.sin(elapsed * 1.8 + phase)))
            pygame.draw.circle(
                screen,
                (value, value, min(255, value + 20)),
                (x, y),
                radius
            )

        for planet in PLANETS:
            draw_orbit(planet[1])

        draw_sun(elapsed)

        planet_positions = get_planet_positions()

        for item in planet_positions:
            name = item["name"]
            x, y = item["x"], item["y"]
            radius = item["radius"]
            rgb = item["color"]

            if name == "Saturn":
                ring_w = max(5, int(radius * 2.15))
                ring_h = max(3, int(radius * 0.72))
                ring_rect = pygame.Rect(0, 0, ring_w * 2, ring_h * 2)
                ring_rect.center = (x, y)
                pygame.draw.ellipse(screen, (125, 111, 82), ring_rect, 2)
                pygame.draw.ellipse(
                    screen, (184, 163, 119),
                    ring_rect.inflate(-max(4, radius // 2), -max(2, radius // 4)),
                    1
                )

            draw_sphere(x, y, radius, rgb)

            planet_index = next(i for i, p in enumerate(PLANETS) if p[0] == name)
            rotation_phase = elapsed * (1.5 + planet_index * 0.18)
            draw_rotation_marker(x, y, radius, rotation_phase)

            if name == "Earth":
                moon_angle = elapsed * 2.4
                moon_x = item["world_x"] + math.cos(moon_angle) * 18
                moon_z = item["world_z"] + math.sin(moon_angle) * 18
                moon = project(moon_x, 0, moon_z)

                if moon:
                    mx, my, moon_factor = moon
                    pygame.draw.circle(
                        screen, (180, 188, 205), (mx, my),
                        max(2, int(3 * moon_factor))
                    )

            if selected_planet == name:
                pygame.draw.circle(screen, WHITE, (x, y), radius + 5, 1)


        if show_labels:
            draw_planet_labels(planet_positions)

        screen.blit(TITLE_FONT.render("3D SOLAR SYSTEM", True, WHITE), (24, 20))
        status = "PAUSED" if paused else "RUNNING"
        draw_text(f"Simulation: {status}    Speed: {speed:.2f}x",
                  27, 57, (160, 190, 230), FONT)
        draw_text("Click a planet to see its information",
                  27, 80, (130, 150, 185), SMALL_FONT)
        if reset_active:
            draw_text("DEFAULT CAMERA  |  Press R to restore previous view",
                      27, 101, (115, 210, 180), SMALL_FONT)

        draw_controls_panel()
        draw_planet_info(selected_planet)

        draw_text("Planet sizes and distances are stylized, not to scale.",
                  24, HEIGHT - 27, (105, 125, 160))

        pygame.display.flip()


    finally:
        pygame.quit()


if __name__ == "__main__":
    run()


