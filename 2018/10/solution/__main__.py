from math import floor

from matplotlib import pyplot as plt
from scipy.optimize import curve_fit

from display import Display
from particle_factory import ParticleFactory


def main(filename: str, plot: bool = False) -> None:
    """
    Guessed that the bounding box will be smallest when the message is shown.
    """
    with open(filename) as f:
        particles = [ParticleFactory.deserialize_particle(_.strip()) for _ in f.readlines()]

    display = Display([_.copy() for _ in particles])
    steps = [0]
    sizes = [display.size]
    previous_steps = 0

    for i in range(20):
        for j in range(1000):
            previous_steps += 1
            display.step()
        steps.append(previous_steps)
        sizes.append(display.size)

    fit_params, *_ = curve_fit(f=parabola, xdata=steps, ydata=sizes)
    min_size_step = floor(get_vertex_x(*fit_params))
    second_display = Display(particles)

    for _ in range(min_size_step):
        second_display.step()

    print(f"After {min_size_step} seconds this message appears:")
    print(second_display)

    if plot:
        plt.plot(steps, sizes)
        plt.plot(steps, [parabola(_, *fit_params) + 1e9 for _ in steps])
        plt.show()


def parabola(x: float, a: float, b: float, c: float):
    return (a * x * x) + (b * x) + c


def get_vertex_x(a: float, b: float, *_):
    return -b / (2 * a)


if __name__ == "__main__":
    main("../input.txt")  # LRGPBHEZ
