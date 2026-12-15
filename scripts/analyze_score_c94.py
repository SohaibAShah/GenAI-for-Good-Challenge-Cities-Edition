import fractions

val = 0.680176504
print(f"Analyzing val = {val}")

for d in range(1, 30000):
    prod = val * d
    diff = abs(prod - round(prod))
    if diff < 0.0005:
        print(f"Match! denom={d}: num={prod:.4f} -> {round(prod)} / {d} = {round(prod)/d:.9f}")
