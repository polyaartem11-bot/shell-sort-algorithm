# Алгоритм сортування Шелла

def shell_sort(arr):
    n = len(arr)  # довжина списку

    gap = n // 2  # початковий крок

    while gap > 0:  # поки крок більше 0
        for i in range(gap, n):  # проходимо по списку
            temp = arr[i]  # беремо елемент
            j = i

            # порівнюємо і міняємо місцями
            while j >= gap and arr[j - gap] > temp:
                arr[j] = arr[j - gap]
                j -= gap

            arr[j] = temp  # ставимо елемент на місце

        gap //= 2  # зменшуємо крок

    return arr


# приклад
data = [34, 8, 64, 51, 32, 21]
print("Було:", data)
print("Стало:", shell_sort(data))
