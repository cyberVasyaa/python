# Задача D: Простейший RLE-декодер
import sys


def main() -> None:
    tokens = sys.stdin.read().split()
    if len(tokens) < 3:
        return

    _k = int(tokens[0])
    current_bit = int(tokens[1])
    n = int(tokens[2])

    runs = [int(x) for x in tokens[3 : 3 + n]]
    decoded: list[str] = []

    for length in runs:
        if length > 0:
            decoded.extend([str(current_bit)] * length)
        current_bit = 1 - current_bit

    print(" ".join(decoded))


if __name__ == "__main__":
    main()
