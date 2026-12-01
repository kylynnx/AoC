from grid_saver import GridSaver
from light_grid import LightGrid


def main(filename: str, steps: int, stuck_corners: bool = False) -> None:
    grid = LightGrid(filename)
    grid.advance(steps=steps, stuck_corners=stuck_corners)
    print(
        f"After {steps} steps{" with the corner lights stuck on" if stuck_corners else ""} a total of {grid.light_count} "
        f"lights are on."
    )


def animate(filename: str, steps: int, image_name: str) -> None:
    grid = LightGrid(filename)
    GridSaver.animate_grid(grid=grid, steps=steps, filename=image_name)


if __name__ == "__main__":
    main("../test.txt", steps=4)
    main("../test.txt", steps=5, stuck_corners=True)
    main("../input.txt", steps=100)
    main("../input.txt", steps=100, stuck_corners=True)
    # animate("../input.txt", steps=3, image_name="../game_of_life.gif")
