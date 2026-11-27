# Задание F: Вычисление контрольной цифры для EAN-13
def main() -> None:
    code12 = input().strip()
    if len(code12) != 12 or not code12.isdigit():
        return

    digits = [int(ch) for ch in code12]

    # В 1-индексации чётные позиции — это индексы 1, 3, 5, 7, 9, 11 (0-индексация)
    even_pos_sum = sum(digits[i] for i in range(1, 12, 2))
    # Нечётные позиции — это индексы 0, 2, 4, 6, 8, 10 (0-индексация)
    odd_pos_sum = sum(digits[i] for i in range(0, 12, 2))

    total = odd_pos_sum + 3 * even_pos_sum
    check_digit = (10 - (total % 10)) % 10

    print(f"{code12}{check_digit}")


if __name__ == "__main__":
    main()
