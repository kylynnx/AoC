from image import Image


class ImageEnhancer:
    def __init__(self, algorithm_string: str) -> None:
        self._algorithm = {idx: int(value == "#") for idx, value in enumerate(algorithm_string)}

    def enhance(self, image: Image, filler: int = 0) -> Image:
        tmp_data, dimension = self._pad_image(image, filler=filler)
        data = self._enhance(tmp_data, dimension, filler=filler)
        return Image(data=data, dimension=dimension)

    @staticmethod
    def _pad_image(image: Image, filler: int) -> tuple[list[int], int]:
        new_dimension = image.dimension + 2
        tmp_data = [filler] * new_dimension

        for row in image.rows:
            tmp_data += [filler] + row + [filler]

        tmp_data += [filler] * new_dimension

        return tmp_data, new_dimension

    def _enhance(self, data: list[int], dimension: int, filler: int) -> list[int]:
        result = [0] * dimension * dimension

        for x in range(dimension):
            for y in range(dimension):
                idx = self._get_index(x=x, y=y, dimension=dimension)
                result[idx] = self._get_pixel_value(data=data, x=x, y=y, dimension=dimension, filler=filler)

        return result

    @staticmethod
    def _get_index(x: int, y: int, dimension: int) -> int:
        return y * dimension + x

    def _get_pixel_value(self, data: list[int], x: int, y: int, dimension: int, filler: int) -> int:
        bitstring = ""
        for difference_y in (-1, 0, 1):
            for difference_x in (-1, 0, 1):
                if x + difference_x >= dimension or y + difference_y >= dimension or x + difference_x < 0 or y + difference_y < 0:
                    bitstring += f"{filler}"
                else:
                    bitstring += str(data[self._get_index(x + difference_x, y + difference_y, dimension)])

        return self._algorithm[int(bitstring, base=2)]
