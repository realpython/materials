import math

print(f"pi = {math.pi}")
print(f"tau = {math.tau}")
print(f"e = {math.e}")

r = 3
circumference = 2 * math.pi * r
print(f"Circumference = 2 * {math.pi:.4} * {r} = {circumference:.4}")

r = 5
area = math.pi * r * r
print(f"Area = {math.pi:.4} * {r} * {r} = {area:.4}")

r = 3
circumference = math.tau * r
print(f"Circumference = {math.tau:.4} * {r} = {circumference:.4}")

print(f"Positive Infinity = {math.inf}")
print(f"Negative Infinity = {-math.inf}")
print(float("inf") == math.inf)
print(math.inf > 1e308)
print(-1e308 > -math.inf)
print(math.inf + 1e308)
print(math.inf / 1e308)
print(math.inf - math.inf)

print(math.nan)
print(math.nan == math.nan)
print(math.isnan(math.nan))
