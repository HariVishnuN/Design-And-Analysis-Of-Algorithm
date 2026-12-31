# Appendix E: Module M5 - Sales Analytics & Report Generator Bound Verification
import math

def m5_ops(n):
    if n <= 1:
        return 1
    return 2 * m5_ops(n // 2) + n * math.log2(n)

def report_gen_f(n):
    return 3 * (n ** 2) + 10 * n * math.log2(n) + 50

if __name__ == "__main__":
    print("=== M5 Recursion Tree Verification: T(n) = 2T(n/2) + n log2(n) ===")
    print(f"{'n':<10}{'T(n) Exact':<20}{'0.5*n*L*(L+1)':<20}")
    print("-" * 50)
    for n in [16, 64, 256, 1024, 4096]:
        L = math.log2(n)
        formula = 0.5 * n * L * (L + 1)
        print(f"{n:<10}{m5_ops(n):<20,.2f}{formula:<20,.2f}")

    print("\n=== Report Generator Theta(n^2) Verification (c1=3, c2=63, n0=1) ===")
    print(f"{'n':<12}{'3*n^2 (c1)':<18}{'f(n) Actual':<20}{'63*n^2 (c2)':<18}{'Holds?'}")
    print("-" * 76)
    for n in [1, 2, 16, 1024, 1_000_000]:
        low = 3 * n * n
        act = report_gen_f(n)
        high = 63 * n * n
        ok = low <= act <= high
        print(f"{n:<12,}{low:<18,.0f}{act:<20,.2f}{high:<18,.0f}{ok}")
