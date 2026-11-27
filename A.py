# Задача A: Расчёт энтропии
import math
from collections import Counter


def main() -> None:
    s = input().strip()
    if not s:
        print("0.00000")
        print("0.00000")
        return

    total = len(s)
    counts = Counter(s)

    entropy = 0.0
    for cnt in counts.values():
        p = cnt / total
        if p > 0.0:
            entropy -= p * math.log2(p)

    if entropy == 0.0:
        print("0.00000")
        print("0.00000")
        return

    alphabet_size = len(counts)
    h_max = math.log2(alphabet_size) if alphabet_size > 1 else 1.0
    redundancy = 1.0 - (entropy / h_max)

    print(f"{entropy:.5f}")
    print(f"{redundancy:.5f}")


if __name__ == "__main__":
    main()
