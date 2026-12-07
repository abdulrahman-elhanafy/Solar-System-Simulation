"""Simple launcher menu for the two solar system simulations."""


def run_menu() -> None:
    """Choose a simulation and return to the menu when it exits."""
    while True:
        print("\nSolar System Simulation")
        print("1. Open 2D simulation")
        print("2. Open 3D simulation")
        print("q. Quit")
        choice = input("> ").strip().lower()

        if choice == "1":
            from importlib import import_module

            import_module("2D.animation_2d").run()
        elif choice == "2":
            from runpy import run_module

            try:
                run_module("3D.planets_3d", run_name="__main__")
            except SystemExit as error:
                if error.code not in (None, 0):
                    raise
        elif choice == "q":
            return
        else:
            print("Choose 1, 2, or q.")
