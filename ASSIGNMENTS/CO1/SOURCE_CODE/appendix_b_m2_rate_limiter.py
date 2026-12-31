# Appendix B: Module M2 - API Rate Limiter
# Verifies that the doubling outer loop runs in Theta(n), not Theta(n log n)

def api_rate_limiter_audit(n):
    i = 1
    total_audits = 0
    iteration = 0
    print(f"{'Iter':<6}{'i (Window)':<14}{'Audits':<10}{'Cumulative':<12}")
    print("-" * 42)
    while i < n:
        iteration += 1
        audits_in_iter = 0
        for _ in range(i):
            audits_in_iter += 1
            total_audits += 1
        print(f"{iteration:<6}{i:<14}{audits_in_iter:<10}{total_audits:<12}")
        i *= 2
    return total_audits

if __name__ == "__main__":
    n = 1024
    total = api_rate_limiter_audit(n)
    print("-" * 42)
    print(f"Exact formula (n - 1) for n={n}: {n - 1}")
    print(f"Measured total Audit calls     : {total}")
    print(f"Team claim n*log2(n)           : {n * 10} (Overestimates by {n * 10 / total:.2f}x)")
