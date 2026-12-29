group_a_approved, group_a_total = 80, 100
group_b_approved, group_b_total = 60, 100
rate_a = group_a_approved / group_a_total
rate_b = group_b_approved / group_b_total
ratio = min(rate_a, rate_b) / max(rate_a, rate_b)
print("approval rate A:", rate_a)
print("approval rate B:", rate_b)
print("bias ratio:", round(ratio, 2), "fair" if ratio >= 0.8 else "check for bias")
