from ursina import *

# =====================================
# Solar System Simulation
# Member 6: 3D Appearance
# =====================================

# Planet colors
PLANET_COLORS = {
    "Mercury": color.rgb(150, 145, 135),
    "Venus": color.rgb(220, 180, 120),
    "Earth": color.rgb(60, 120, 220),
    "Mars": color.rgb(190, 75, 50),
    "Jupiter": color.rgb(200, 160, 120),
    "Saturn": color.rgb(210, 190, 140),
    "Uranus": color.rgb(120, 200, 200),
    "Neptune": color.rgb(50, 90, 200)
}


# 1. Space Background
def create_background():

    scene.background = color.rgb(3, 3, 15)


# 2. Stars Background
def create_stars(number=200):

    for i in range(number):

        x = random.uniform(-100, 100)
        y = random.uniform(-100, 100)
        z = random.uniform(-100, 100)

        Entity(
            model='sphere',
            color=color.white,
            scale=0.08,
            position=(x, y, z)
        )


# 3. Sun Lighting
def create_sun_light():

    light = PointLight(
        parent=scene,
        color=color.rgb(255, 220, 150)
    )

    light.position = (0, 0, 0)
    light.intensity = 1.5

    return light


# 4. Sun Appearance
def apply_sun_appearance(sun):

    sun.color = color.rgb(255, 180, 30)
    sun.shader = lit_with_shadows_shader

    return sun


# 5. Planet Appearance
def apply_planet_appearance(planet, planet_name):

    planet.color = PLANET_COLORS.get(
        planet_name,
        color.white
    )

    planet.shader = lit_with_shadows_shader

    return planet


# 6. Saturn Rings
def create_saturn_rings(saturn):

    outer_ring = Entity(
        parent=saturn,
        model='circle',
        scale=2.2,
        rotation=(90, 0, 0),
        color=color.rgb(190, 170, 130),
        double_sided=True
    )

    inner_ring = Entity(
        parent=saturn,
        model='circle',
        scale=1.5,
        rotation=(90, 0, 0),
        color=color.rgb(3, 3, 15),
        double_sided=True
    )

    return outer_ring, inner_ring


# 7. Apply All Appearance Settings
def setup_appearance(sun, planets):

    create_background()
    create_stars()
    create_sun_light()

    apply_sun_appearance(sun)

    for planet_name, planet in planets.items():

        apply_planet_appearance(
            planet,
            planet_name
        )

        if planet_name == "Saturn":
            create_saturn_rings(planet)
