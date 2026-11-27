# Задача C: Вероятность ошибки
import math
import sys


def main() -> None:
    tokens = sys.stdin.read().split()
    if len(tokens) < 3:
        return

    n = int(tokens[0])
    p = float(tokens[1])
    m = int(tokens[2])

    q_vals = [int(x) for x in tokens[3 : 3 + m]]
    detected_multiplicities = {q for q in q_vals if 1 <= q <= n}

    err_without_alg = 1.0 - ((1.0 - p) ** n)

    undetected_err = 0.0
    for k in range(1, n + 1):
        if k not in detected_multiplicities:
            undetected_err += math.comb(n, k) * (p ** k) * ((1.0 - p) ** (n - k))

    denom = undetected_err if undetected_err > 0.0 else 1e-12
    gain = err_without_alg / denom
    print(f"{gain:.5f}")


if __name__ == "__main__":
    main()
