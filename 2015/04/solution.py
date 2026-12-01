import hashlib


def get_hash(to_hash: str) -> str:
    return hashlib.md5(to_hash.encode("ascii")).hexdigest()


def search_solution(input_cipher: str, goal_start: str = "00000", starting_step: int = 0) -> int:
    result = starting_step
    found_hash = "notAHash"

    while not found_hash.startswith(goal_start):
        result += 1
        found_hash = get_hash(f"{input_cipher}{result}")

    return result


def main(input_cipher: str) -> None:
    result = search_solution(input_cipher=input_cipher)
    print(f"With 5 zeros the solution is {result}.")

    result = search_solution(input_cipher=input_cipher, goal_start="000000", starting_step=result)
    print(f"For 6 zeros the solution is {result}.")


if __name__ == "__main__":
    main(input_cipher="abcdef")
    main(input_cipher="yzbqklnj")
