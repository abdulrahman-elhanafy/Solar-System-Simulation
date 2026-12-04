"""Simple launcher menu contract shared by the two simulation modes."""


def run_menu() -> None:
    """Choose a simulation mode and return when that mode exits."""
    while True:
        print("\nSolar System Simulation")
        print("1. Open 2D simulation")
        print("2. Open 3D simulation")
        print("q. Quit")
        choice = input("> ").strip().lower()

        if choice == "1":
            from importlib import import_module

            import_module("2D.scene").run()
        elif choice == "2":
            from importlib import import_module

            import_module("3D.scene").run()
        elif choice == "q":
            return
        else:
            print("Choose 1, 2, or q.")
