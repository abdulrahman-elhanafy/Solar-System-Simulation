
import pygame

PLANETS_DATA = {

    "Mercury": {
        "name": "Mercury",
        "type": "Terrestrial Planet",
        "distance_from_sun": "57.9 million km",
        "diameter": "4,879 km",
        "orbital_period": "88 Earth days",
        "rotation_period": "58.6 Earth days",
        "number_of_moons": 0,
        "temperature": "-180 to 430 °C",
        "description": "The smallest planet and the closest planet to the Sun.",
        "color": (169, 169, 169)
    },

    "Venus": {
        "name": "Venus",
        "type": "Terrestrial Planet",
        "distance_from_sun": "108.2 million km",
        "diameter": "12,104 km",
        "orbital_period": "225 Earth days",
        "rotation_period": "243 Earth days",
        "number_of_moons": 0,
        "temperature": "About 465 °C",
        "description": "The hottest planet in the Solar System.",
        "color": (238, 203, 173)
    },

    "Earth": {
        "name": "Earth",
        "type": "Terrestrial Planet",
        "distance_from_sun": "149.6 million km",
        "diameter": "12,742 km",
        "orbital_period": "365.25 days",
        "rotation_period": "24 hours",
        "number_of_moons": 1,
        "temperature": "About 15 °C (average)",
        "description": "Our home planet and the only known planet with life.",
        "color": (65, 105, 225)
    },

    "Mars": {
        "name": "Mars",
        "type": "Terrestrial Planet",
        "distance_from_sun": "227.9 million km",
        "diameter": "6,779 km",
        "orbital_period": "687 Earth days",
        "rotation_period": "24.6 hours",
        "number_of_moons": 2,
        "temperature": "About -65 °C (average)",
        "description": "Known as the Red Planet because of its reddish surface.",
        "color": (205, 92, 92)
    },

    "Jupiter": {
        "name": "Jupiter",
        "type": "Gas Giant",
        "distance_from_sun": "778.6 million km",
        "diameter": "139,820 km",
        "orbital_period": "11.86 Earth years",
        "rotation_period": "9.9 hours",
        "number_of_moons": 95,
        "temperature": "About -110 °C (cloud tops)",
        "description": "The largest planet in the Solar System.",
        "color": (218, 165, 105)
    },

    "Saturn": {
        "name": "Saturn",
        "type": "Gas Giant",
        "distance_from_sun": "1.43 billion km",
        "diameter": "116,460 km",
        "orbital_period": "29.45 Earth years",
        "rotation_period": "10.7 hours",
        "number_of_moons": 274,
        "temperature": "About -140 °C (cloud tops)",
        "description": "Famous for its beautiful and visible ring system.",
        "color": (238, 214, 175)
    },

    "Uranus": {
        "name": "Uranus",
        "type": "Ice Giant",
        "distance_from_sun": "2.87 billion km",
        "diameter": "50,724 km",
        "orbital_period": "84 Earth years",
        "rotation_period": "17.2 hours",
        "number_of_moons": 28,
        "temperature": "About -195 °C",
        "description": "An ice giant that rotates on its side.",
        "color": (127, 219, 226)
    },

    "Neptune": {
        "name": "Neptune",
        "type": "Ice Giant",
        "distance_from_sun": "4.50 billion km",
        "diameter": "49,244 km",
        "orbital_period": "165 Earth years",
        "rotation_period": "16.1 hours",
        "number_of_moons": 16,
        "temperature": "About -200 °C",
        "description": "The farthest planet from the Sun.",
        "color": (65, 105, 225)
    }
}


# Get information about a selected planet
def get_planet_info(planet_name):
    return PLANETS_DATA.get(planet_name)

# Handle planet selection
def select_planet(planet_name):
    planet_info = get_planet_info(planet_name)
    
    if planet_info:
        return planet_info
    
    return None


# Display the planet information window
def draw_planet_info(screen, planet_info):

    if planet_info is None:
        return

    # Create fonts
    title_font = pygame.font.SysFont("Arial", 28, bold=True)
    info_font = pygame.font.SysFont("Arial", 18)

    # Draw information panel
    panel = pygame.Rect(20, 20, 350, 400)

    pygame.draw.rect(screen, (30, 30, 45), panel, border_radius=15)
    pygame.draw.rect(screen, (255, 255, 255), panel, 2, border_radius=15)

    # Draw planet name
    title = title_font.render(
        planet_info["name"], True, planet_info["color"]
    )

    screen.blit(title, (40, 40))

    # Information to display
    information = [
        f"Type: {planet_info['type']}",
        f"Distance: {planet_info['distance_from_sun']}",
        f"Diameter: {planet_info['diameter']}",
        f"Orbital Period: {planet_info['orbital_period']}",
        f"Rotation: {planet_info['rotation_period']}",
        f"Moons: {planet_info['number_of_moons']}",
        f"Temperature: {planet_info['temperature']}"
    ]

    # Draw information lines
    y_position = 100

    for line in information:
        text = info_font.render(line, True, (255, 255, 255))
        screen.blit(text, (40, y_position))
        y_position += 35

    # Draw planet description
    description = info_font.render(
        planet_info["description"], True, (200, 200, 200)
    )

    screen.blit(description, (40, 350))



# Close the information window
def close_planet_info():
    return None
