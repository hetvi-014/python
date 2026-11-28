import sys
from fractions import Fraction
from decimal import Decimal as d


ideal_temp = 95.5
current_temp = 95.49

print(f"ideal_temp: {ideal_temp}")
print(f"current_temp: {current_temp}")
print(f"Difference_temp: {ideal_temp - current_temp}")
print(sys.float_info)

