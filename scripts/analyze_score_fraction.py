from fractions import Fraction

s = 0.669722222
print("s =", s)
f = Fraction(s).limit_denominator(2000)
print("Fraction:", f, "float:", float(f))
for d in [60, 120, 180, 200, 240, 300, 360, 400, 480, 600, 720]:
    val = s * d
    diff = abs(val - round(val))
    if diff < 0.01:
        print(f"Exact match! Denominator {d}: num = {val:.4f} -> {round(val)} / {d}")
    else:
        print(f"denom {d}: num = {val:.4f}")
