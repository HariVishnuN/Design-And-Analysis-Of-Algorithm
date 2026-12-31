# Appendix A: Module M1 - Duplicate-Listing Detector
# Compares Nested-Loop O(n^2) vs Hash-Set Redesign O(n)

def duplicate_detector_naive(products):
    """Current design: compares every pair (i, j) with j > i."""
    n = len(products)
    comparisons = 0
    duplicates = []
    for i in range(n - 1):
        for j in range(i + 1, n):
            comparisons += 1
            if products[i] == products[j]:
                duplicates.append(j)
    return duplicates, comparisons

def duplicate_detector_hash(products):
    """Redesigned version: single pass using a hash set."""
    seen = set()
    checks = 0
    duplicates = []
    for idx, prod in enumerate(products):
        checks += 1
        if prod in seen:
            duplicates.append(idx)
        else:
            seen.add(prod)
    return duplicates, checks

if __name__ == "__main__":
    sample_products = [
        ("Phone X", "SellerA"),
        ("Laptop Pro", "SellerB"),
        ("Phone X", "SellerA"),
        ("Watch S", "SellerC"),
        ("Laptop Pro", "SellerB"),
    ]
    n = len(sample_products)
    dups_naive, comps_naive = duplicate_detector_naive(sample_products)
    dups_hash, comps_hash = duplicate_detector_hash(sample_products)

    print(f"Input size n = {n}")
    print(f"Formula n*(n-1)/2 = {n * (n - 1) // 2}")
    print(f"Naive O(n^2)  -> Duplicates: {dups_naive}, Comparisons: {comps_naive}")
    print(f"Hash  O(n)    -> Duplicates: {dups_hash}, Checks: {comps_hash}")
