"""Entry point for the Ursina based 3D view."""


def run() -> None:
    """Start the 3D scene and return when its window closes."""
    from importlib import import_module

    from ursina import Entity, Ursina, camera, window

    app = Ursina()
    window.title = "Solar System — 3D"

    sun = Entity(model="sphere", scale=1.4, position=(0, 0, 0))
    planet_specs = (
        ("Mercury", 2.5, 0.32),
        ("Venus", 4.0, 0.48),
        ("Earth", 5.8, 0.5),
        ("Mars", 7.8, 0.38),
        ("Jupiter", 10.2, 0.9),
        ("Saturn", 13.0, 0.75),
        ("Uranus", 16.0, 0.62),
        ("Neptune", 18.8, 0.6),
    )
    planets = {
        name: Entity(
            model="sphere",
            scale=scale,
            position=(distance, 0, 0),
        )
        for name, distance, scale in planet_specs
    }

    appearance = import_module("3D.appearance_3d")
    appearance.setup_appearance(sun, planets)

    camera.position = (0, 12, -34)
    camera.look_at((0, 0, 0))
    app.run()
