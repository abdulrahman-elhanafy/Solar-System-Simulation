"""Thin launcher for the Solar System Simulation."""

import argparse
import importlib
import traceback


def main():
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--console", action="store_true")
    group.add_argument("--scene2d", action="store_true")
    group.add_argument("--ursina", action="store_true")
    args = parser.parse_args()

    if args.console:
        importlib.import_module("UI.menu").run_menu()
        return
    if args.scene2d:
        importlib.import_module("2D.scene").run()
        return
    if args.ursina:
        importlib.import_module("3D.scene").run()
        return

    ui = importlib.import_module("UI.solar_system_ui")
    while True:
        choice = ui.run_ui()
        if choice is None:
            break
        mode, planet = choice
        # TODO: The selected planet is not consumed by the simulations yet.
        print(f"Selected planet: {planet}")
        try:
            if mode == "2D":
                importlib.import_module("2D.animation_2d").run()
            elif mode == "3D":
                importlib.import_module("3D.animation_3d").run()
        except Exception:
            traceback.print_exc()


if __name__ == "__main__":
    main()
