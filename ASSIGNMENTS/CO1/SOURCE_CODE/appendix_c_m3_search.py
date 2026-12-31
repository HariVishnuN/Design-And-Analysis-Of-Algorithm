# Appendix C: Module M3 - Product Search (S1 Sequential & S2 Binary Search)

def sequential_search(arr, target):
    comparisons = 0
    for idx, val in enumerate(arr):
        comparisons += 1
        if val == target:
            return idx, comparisons
    return -1, comparisons

def binary_search_iterative(arr, target):
    low, high = 0, len(arr) - 1
    comparisons = 0
    while low <= high:
        mid = (low + high) // 2
        comparisons += 1
        if arr[mid] == target:
            return mid, comparisons
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1, comparisons

def binary_search_recursive(arr, target, low, high, comps=0):
    if low > high:
        return -1, comps
    mid = (low + high) // 2
    comps += 1
    if arr[mid] == target:
        return mid, comps
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, high, comps)
    else:
        return binary_search_recursive(arr, target, low, mid - 1, comps)

def s1_average_case_formula(n, p):
    return p * (n + 1) / 2 + n * (1 - p)

if __name__ == "__main__":
    sorted_ids = list(range(1, 1025))
    target_present = 733
    target_absent = 9999

    print("=== Search Verification (n = 1,024) ===")
    print("S1 Sequential (present) :", sequential_search(sorted_ids, target_present))
    print("S1 Sequential (absent)  :", sequential_search(sorted_ids, target_absent))
    print("S2 Binary Iter (present):", binary_search_iterative(sorted_ids, target_present))
    print("S2 Binary Iter (absent) :", binary_search_iterative(sorted_ids, target_absent))
    print("S2 Binary Rec  (absent) :", binary_search_recursive(sorted_ids, target_absent, 0, len(sorted_ids) - 1))

    n_big = 1_000_000
    print("\n=== S1 Average Case Formula (n = 1,000,000) ===")
    for p in [1.0, 0.75, 0.5, 0.0]:
        print(f"p = {p:.2f} -> C_avg = {s1_average_case_formula(n_big, p):,.2f} comparisons")
