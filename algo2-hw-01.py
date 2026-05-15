def max_min(arr):
    if len(arr) == 0:
        return None

    def helper(left, right):
        # Якщо в підмасиві один елемент
        if left == right:
            return arr[left], arr[left]

        # Якщо в підмасиві два елементи
        if right == left + 1:
            if arr[left] < arr[right]:
                return arr[left], arr[right]
            else:
                return arr[right], arr[left]

        # Ділимо масив навпіл
        mid = (left + right) // 2

        left_min, left_max = helper(left, mid)
        right_min, right_max = helper(mid + 1, right)

        # Об'єднуємо результати
        return min(left_min, right_min), max(left_max, right_max)

    return helper(0, len(arr) - 1)


arr = [7, 2, 9, -3, 5, 10, 1]

result = max_min(arr)

print(result)