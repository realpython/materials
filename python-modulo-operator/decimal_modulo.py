import decimal
import math

print(repr(decimal.Decimal(15) % decimal.Decimal(4)))
print(repr(decimal.Decimal(240) % decimal.Decimal(13)))

print(repr(decimal.Decimal("12.5") % decimal.Decimal("5.5")))
print(repr(decimal.Decimal("13.3") % decimal.Decimal("1.1")))

print(-17 % 3)  # Sign of the divisor
print(repr(decimal.Decimal(-17) % decimal.Decimal(3)))  # Sign of the dividend
print(17 % -3)  # Sign of the divisor
print(repr(decimal.Decimal(17) % decimal.Decimal(-3)))  # Sign of dividend
print(-13.3 % 1.1)  # Sign of the divisor
print(repr(decimal.Decimal("-13.3") % decimal.Decimal("1.1")))

print(math.fmod(-13.3, 1.1))
