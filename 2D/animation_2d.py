"""Pygame entry point for the 2D solar system view."""

import math

planets = [
    {"name": "Mercury", "orbit": 48,  "size": 4,  "color": (175, 175, 175), "speed": 4.15},
    {"name": "Venus",   "orbit": 78,  "size": 7,  "color": (225, 185, 115), "speed": 1.62},
    {"name": "Earth",   "orbit": 112, "size": 8,  "color": (75, 145, 245),  "speed": 1.00},
    {"name": "Mars",    "orbit": 148, "size": 6,  "color": (220, 90, 65),   "speed": 0.53},
    {"name": "Jupiter", "orbit": 190, "size": 15, "color": (215, 165, 115), "speed": 0.084},
    {"name": "Saturn",  "orbit": 232, "size": 13, "color": (225, 205, 150), "speed": 0.034},
    {"name": "Uranus",  "orbit": 270, "size": 10, "color": (130, 205, 210), "speed": 0.012},
    {"name": "Neptune", "orbit": 305, "size": 10, "color": (75, 115, 235),  "speed": 0.006},
]
for index, p in enumerate(planets):
    p["start"] = index * 0.72        
    p["angle"] = p["start"]

moon = {"orbit": 20, "speed": 8.0, "angle": 0.0}   

state = {"paused": False, "multiplier": 1.0}


def T(tx, ty):
    return [[1, 0, tx],
            [0, 1, ty],
            [0, 0, 1]]


def R(a):
    c, s = math.cos(a), math.sin(a)
    return [[c, -s, 0],
            [s,  c, 0],
            [0,  0, 1]]


def mat_vec_mul(M, v):
    return [sum(M[i][j] * v[j] for j in range(3)) for i in range(3)]

def update(dt):
    if state["paused"]:
        return
    for p in planets:
        p["angle"] += p["speed"] * state["multiplier"] * dt
    moon["angle"] += moon["speed"] * state["multiplier"] * dt


def get_positions():
    pos = {}

    for p in planets:
        x, y, _ = mat_vec_mul(R(p["angle"]), [p["orbit"], 0, 1])
        pos[p["name"]] = (x, y)

    ex, ey = pos["Earth"]
    point = mat_vec_mul(R(moon["angle"]), [moon["orbit"], 0, 1])  
    x, y, _ = mat_vec_mul(T(ex, ey), point)                         
    pos["Moon"] = (x, y)

    return pos


def toggle_pause():
    state["paused"] = not state["paused"]


def speed_up():
    state["multiplier"] *= 1.5


def slow_down():
    state["multiplier"] /= 1.5


def reset():
    for p in planets:
        p["angle"] = p["start"]
    moon["angle"] = 0.0
    state["multiplier"] = 1.0


def run() -> None:
    """Open the Pygame window and return when it is closed."""
    import pygame

    pygame.init()
    try:
        screen = pygame.display.set_mode((1000, 700))
        pygame.display.set_caption("Solar System — 2D")
        clock = pygame.time.Clock()
        label_font = pygame.font.Font(None, 20)
        small_font = pygame.font.Font(None, 16)
        info_font = pygame.font.Font(None, 26)
        center = (500, 350)
        running = True


        while running:
            dt = clock.tick(60) / 1000             
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        toggle_pause()
                    elif event.key == pygame.K_r:
                        reset()
                    elif event.key in (pygame.K_PLUS, pygame.K_EQUALS, pygame.K_KP_PLUS):
                        speed_up()
                    elif event.key in (pygame.K_MINUS, pygame.K_KP_MINUS):
                        slow_down()

            update(dt)                              
            positions = get_positions()

    
            screen.fill((10, 14, 30))


            for p in planets:
                pygame.draw.circle(screen, (48, 58, 82), center, p["orbit"], 1)
                x = center[0] + positions[p["name"]][0]
                y = center[1] + positions[p["name"]][1]
                pygame.draw.circle(screen, p["color"], (round(x), round(y)), p["size"])
                label = label_font.render(p["name"], True, (205, 210, 225))
                screen.blit(label, (round(x) + p["size"] + 4, round(y) - 8))

            mx = center[0] + positions["Moon"][0]
            my = center[1] + positions["Moon"][1]
            pygame.draw.circle(screen, (200, 200, 200), (round(mx), round(my)), 3)

            pygame.draw.circle(screen, (255, 190, 55), center, 25) 

            status = "PAUSED" if state["paused"] else f"x{state['multiplier']:.1f}"
            screen.blit(info_font.render(f"Speed: {status}", True, (255, 255, 255)), (15, 15))
            screen.blit(label_font.render("Space: pause | +/-: speed | R: reset",
                                          True, (150, 160, 180)), (15, 42))

            pygame.display.flip()
    finally:
        pygame.quit()


if __name__ == "__main__":
    run()
