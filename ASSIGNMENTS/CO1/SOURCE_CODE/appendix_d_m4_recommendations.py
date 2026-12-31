# Appendix D: Module M4 - Recommendation Engine Recurrence Simulation
# Current: T(n) = 4T(n/2) + n  => Theta(n^2)
# Redesign: T(n) = 2T(n/2) + n => Theta(n log n)

def m4_current_ops(n):
    if n <= 1:
        return 1
    return 4 * m4_current_ops(n // 2) + n

def m4_redesign_ops(n):
    if n <= 1:
        return 1
    return 2 * m4_redesign_ops(n // 2) + n

if __name__ == "__main__":
    print(f"{'n':<10}{'M4 Current (4T(n/2)+n)':<26}{'M4 Redesign (2T(n/2)+n)':<26}{'Ratio':<10}")
    print("-" * 72)
    for n in [16, 64, 256, 1024, 4096]:
        cur = m4_current_ops(n)
        red = m4_redesign_ops(n)
        print(f"{n:<10}{cur:<26,}{red:<26,}{cur / red:<10.2f}x")

    n1, n2 = 1024, 2048
    print("\n=== Doubling Test (n = 1,024 -> 2,048) ===")
    print(f"M4 Current growth factor : {m4_current_ops(n2) / m4_current_ops(n1):.2f}x (expected ~4.00x)")
    print(f"M4 Redesign growth factor: {m4_redesign_ops(n2) / m4_redesign_ops(n1):.2f}x (expected ~2.10x)")
