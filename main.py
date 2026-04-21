# main.py
def max_dragon_power(n: int) -> int:
    """
    Вычисляет максимально возможную силу драконьей стаи.
    Сила = произведение количества голов у каждого дракона.
    Сумма голов = n, каждый дракон имеет ≤ 7 голов.
    """
    if n <= 0:
        return 0
    if n == 1:
        return 1
    if n == 2:
        return 2
    if n == 3:
        return 3

    # Оптимальная стратегия: разбиение на тройки и двойки
    remainder = n % 3
    if remainder == 0:
        return 3 ** (n // 3)
    elif remainder == 1:
        # Заменяем 3+1 на 2+2, так как 2*2 > 3*1
        return 3 ** (n // 3 - 1) * 4
    else:  # remainder == 2
        return 3 ** (n // 3) * 2

if __name__ == "__main__":
    try:
        # Ввод N из консоли или аргумента командной строки
        import sys
        if len(sys.argv) > 1:
            n = int(sys.argv[1])
        else:
            n = int(input("Введите общее количество голов N (1-99): "))
            
        if not (0 < n < 100):
            print("Ошибка: N должно быть натуральным числом от 1 до 99.")
        else:
            result = max_dragon_power(n)
            print(f"Максимально возможная сила стаи при N={n}: {result}")
    except ValueError:
        print("Ошибка ввода: пожалуйста, введите целое число.")