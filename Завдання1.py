def process_array(arr, L):
    # 1) Обчислити добуток R
    R = 1
    found = False
    for i in range(0, len(arr), 2):  # парні індекси
        if arr[i] < 0 and arr[i] <= L:
            R *= arr[i]
            found = True

    if not found:
        R = 0

    # 2) Поділити додатні елементи на R
    if R != 0:
        for i in range(len(arr)):
            if arr[i] > 0:
                arr[i] = arr[i] / R

    # 3) Знайти мін та макс (функція)
    def min_max(a):
        return min(a), max(a)

    mn, mx = min_max(arr)

    # 4) Сортування між мін і макс
    i_min = arr.index(mn)
    i_max = arr.index(mx)

    start = min(i_min, i_max)
    end = max(i_min, i_max)

    middle = sorted(arr[start+1:end])
    result = arr[:start+1] + middle + arr[end:]

    return R, mn, mx, result


# --- Основна програма ---
arr = list(map(int, input("Введіть масив через пробіли: ").split()))
L = int(input("Введіть число L: "))

R, minimum, maximum, sorted_arr = process_array(arr, L)

print("\nРезультати:")
print("Добуток R:", R)
print("Мінімальний елемент:", minimum)
print("Максимальний елемент:", maximum)
print("Масив після обробки:", sorted_arr)