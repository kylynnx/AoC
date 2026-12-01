from image import Image
from image_enhancer import ImageEnhancer


def main(input_file: str) -> None:
    with open(input_file, "r") as f:
        algorithm_string, image_string  = f.read().split("\n\n")

    toggle_filler = algorithm_string.startswith("#")

    image_enhancer = ImageEnhancer(algorithm_string)
    rows = image_string.split("\n")
    initial_dimension = len(rows)
    data = [int(_ == "#") for _ in "".join(rows)]
    image = Image(data, dimension=initial_dimension)

    for i in range(1, 50 + 1):
        # If the algorithm starts with '#' a pixel surrounded with unlit pixels before will light up in the next step
        # Meaning the infinite background flashes on and off every step
        filler = 1 if toggle_filler and i % 2 == 0 else 0
        image = image_enhancer.enhance(image, filler=filler)

        if i == 2:
            print(f"After enhancing the image twice {image.lit_pixels} are lit.")

    print(f"After enhancing 50 times {image.lit_pixels} pixels are lit.")


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
