s = input().strip()

# читаем ровно 12 цифр (ведущие нули важны, поэтому работаем со строкой)
odd_sum = sum(int(s[i]) for i in range(0, 12, 2))   # позиции 1,3,...,11
even_sum = sum(int(s[i]) for i in range(1, 12, 2))  # позиции 2,4,...,12

total = odd_sum + even_sum * 3
check = (10 - total % 10) % 10

print(s + str(check))
