import math

# A: 1000 users, 100 conversions; B: 1000 users, 130 conversions
n_a, conv_a = 1000, 100
n_b, conv_b = 1000, 130
p_a, p_b = conv_a / n_a, conv_b / n_b
p = (conv_a + conv_b) / (n_a + n_b)
se = math.sqrt(p * (1 - p) * (1 / n_a + 1 / n_b))
z = (p_b - p_a) / se
print("conversion A:", p_a, "B:", p_b)
print("z-score:", round(z, 2))
print("significant at 95%:", abs(z) > 1.96)
