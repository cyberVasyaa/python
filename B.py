# Задача B: Средняя длина кодового слова
import sys


def main() -> None:
    tokens = sys.stdin.read().split()
    if not tokens:
        print("0.00000")
        return

    n = int(tokens[0])
    idx = 1
    code_lengths: dict[str, int] = {}

    for _ in range(n):
        if idx + 1 >= len(tokens):
            break
        symbol = tokens[idx]
        codeword = tokens[idx + 1]
        code_lengths[symbol] = len(codeword)
        idx += 2

    message = tokens[idx] if idx < len(tokens) else ""
    if not message:
        print("0.00000")
        return

    total_bits = sum(code_lengths.get(ch, 0) for ch in message)
    avg_len = total_bits / len(message)
    print(f"{avg_len:.5f}")


if __name__ == "__main__":
    main()
