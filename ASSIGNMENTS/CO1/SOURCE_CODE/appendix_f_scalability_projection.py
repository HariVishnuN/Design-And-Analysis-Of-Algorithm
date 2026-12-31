# Appendix F: ShopSphere Scalability Projection Summary (n = 100,000 & n = 1,000,000)
import math

OPS_PER_SEC = 1e8
SLA_LIMIT_SEC = 600.0  # 10 minutes

def estimate_modules(n):
    L = math.log2(n)
    return [
        ("M1 (Duplicate Detector)",   "Theta(n^2)",      0.5 * n * n),
        ("M2 (API Rate Limiter)",     "Theta(n)",        n - 1),
        ("M3 - S2 (Binary Search)",   "Theta(log2 n)",   math.floor(L) + 1),
        ("M4 Current (Replicated)",   "Theta(n^2)",      n * n),
        ("M4 Redesign (No Rep.)",     "Theta(n log2 n)", n * L),
        ("M5 (Sales Analytics)",      "Theta(n log2 n)", n * L * L),
    ]

if __name__ == "__main__":
    n = 1_000_000
    print(f"=== ShopSphere Scalability Audit at n = {n:,} (SLA = {SLA_LIMIT_SEC:.0f} s) ===")
    print(f"{'Module':<28}{'Complexity':<18}{'Est. Ops':<16}{'Runtime (s)':<14}{'Status'}")
    print("-" * 86)
    for name, comp, ops in estimate_modules(n):
        runtime = ops / OPS_PER_SEC
        status = "PASS" if runtime <= SLA_LIMIT_SEC else "FAIL (REDESIGN)"
        print(f"{name:<28}{comp:<18}{ops:<16.2e}{runtime:<14.6f}{status}")
