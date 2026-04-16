# merge_sort_runnable.py
def merge_sort(arr):
    """In-place merge sort. Mengurutkan list arr langsung."""
    if len(arr) <= 1:
        return

    mid = len(arr) // 2
    left = arr[:mid]
    right = arr[mid:]

    # rekursif
    merge_sort(left)
    merge_sort(right)

    # merge
    i = j = k = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            arr[k] = left[i]
            i += 1
        else:
            arr[k] = right[j]
            j += 1
        k += 1

    # sisa left
    while i < len(left):
        arr[k] = left[i]
        i += 1
        k += 1

    # sisa right
    while j < len(right):
        arr[k] = right[j]
        j += 1
        k += 1


if __name__ == "__main__":
    X = [19, 10, 15, 3, 8, 2]
    print("Sebelum:", X)
    merge_sort(X)
    print("Sesudah :", X)
