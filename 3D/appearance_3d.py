"""Appearance helpers for the Ursina based 3D view."""

from math import cos, sin, tau
from random import Random

from ursina import Entity, Mesh, color, scene
from ursina.lights import PointLight
from ursina.shaders import lit_with_shadows_shader


PLANET_COLORS = {
    "Mercury": (150, 145, 135),
    "Venus": (220, 180, 120),
    "Earth": (60, 120, 220),
    "Mars": (190, 75, 50),
    "Jupiter": (200, 160, 120),
    "Saturn": (210, 190, 140),
    "Uranus": (120, 200, 200),
    "Neptune": (50, 90, 200),
}


# 1. Space Background
def create_background() -> None:
    """Set a dark background for the active Ursina scene."""
    scene.background = color.rgb(3, 3, 15)


# 2. Stars Background
def create_stars(count: int = 120, seed: int = 0) -> list[Entity]:
    """Add a repeatable field of small stars to the active scene."""
    generator = Random(seed)  # same seed -> same star positions every run
    stars = []
    for _ in range(count):
        position = tuple(generator.uniform(-60, 60) for _ in range(3))
        stars.append(
            Entity(
                model="sphere",
                color=color.rgb(205, 215, 255),
                scale=0.08,
                position=position,
            )
        )
    return stars


# 3. Sun Lighting
def create_sun_light() -> PointLight:
    """Create the point light used by the Sun and planets."""
    light = PointLight(parent=scene, color=color.rgb(255, 220, 150))
    light.position = (0, 0, 0)
    light.intensity = 1.5
    return light


# 4. Sun Appearance
def apply_sun_appearance(sun: Entity) -> Entity:
    """Apply the project's warm Sun color and lighting shader."""
    sun.color = color.rgb(255, 180, 30)
    sun.shader = lit_with_shadows_shader
    return sun


# 5. Planet Appearance
def apply_planet_appearance(planet: Entity, planet_name: str) -> Entity:
    """Apply the configured color and lighting shader to one planet."""
    rgb = PLANET_COLORS.get(planet_name, (240, 240, 240))
    planet.color = color.rgb(*rgb)
    planet.shader = lit_with_shadows_shader
    return planet


# 6. Saturn Rings
def create_saturn_rings(saturn: Entity) -> Entity:
    """Create a hollow mesh ring around Saturn without covering its center."""
    segments = 96
    inner_radius = 1.6
    outer_radius = 2.7

    # Two vertices per angle: one on the inner circle, one on the outer circle.
    vertices = []
    for index in range(segments):
        angle = tau * index / segments
        x, z = cos(angle), sin(angle)
        vertices.append((inner_radius * x, 0, inner_radius * z))  # even index
        vertices.append((outer_radius * x, 0, outer_radius * z))  # odd index

    # Each segment of the ring is a quad = 2 triangles.
    triangles = []
    for index in range(segments):
        current = index * 2
        following = ((index + 1) % segments) * 2  # wraps around to close the ring
        triangles.append((current, current + 1, following + 1))
        triangles.append((current, following + 1, following))

    mesh = Mesh(vertices=vertices, triangles=triangles, mode="triangle")
    return Entity(
        parent=saturn,
        model=mesh,
        color=color.rgb(190, 170, 130),
        double_sided=True,
    )


# 7. Apply All Appearance Settings
def setup_appearance(sun: Entity, planets: dict[str, Entity]) -> dict[str, object]:
    """Apply shared appearance settings and return created scene objects."""
    create_background()
    stars = create_stars()
    light = create_sun_light()
    apply_sun_appearance(sun)

    rings = None
    for name, planet in planets.items():
        apply_planet_appearance(planet, name)
        if name == "Saturn":
            rings = create_saturn_rings(planet)

    return {"stars": stars, "light": light, "saturn_rings": rings}
