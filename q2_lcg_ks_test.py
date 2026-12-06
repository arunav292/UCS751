
"""
UCS751 Assignment 1 - Question 2
Mixed LCG  X(n+1) = (9 X(n) + 5) mod 16,  X(0) = 3

(a) Hull-Dobell full period check
(b) first 8 random numbers
(c) KS uniformity test 
(d) why 1-D tests are not enough (RANDU)
"""

import math

a = 9
c = 5
m = 16
seed = 3

def prime_factors(n):
    factors = []
    d = 2

    while d <= n:
        if n % d == 0:
            if d not in factors:
                factors.append(d)
            n = n // d
        else:
            d = d + 1

    return factors


def generate_numbers(a, c, m, seed, count):
    numbers = []
    x = seed

    for i in range(count):
        x = (a * x + c) % m
        numbers.append(x)

    return numbers


print("(a) Hull-Dobell Theorem")

g = math.gcd(c, m)
print("GCD of c and m =", g)

if g == 1:
    print("Condition 1 is satisfied")
else:
    print("Condition 1 is not satisfied")

factors = prime_factors(m)
print("Prime factors of m =", factors)

condition2 = True
for p in factors:
    if (a - 1) % p != 0:
        condition2 = False

if condition2:
    print("Condition 2 is satisfied")
else:
    print("Condition 2 is not satisfied")

condition3 = True
if m % 4 == 0:
    if (a - 1) % 4 != 0:
        condition3 = False

if condition3:
    print("Condition 3 is satisfied")
else:
    print("Condition 3 is not satisfied")

if g == 1 and condition2 and condition3:
    print("Full period is obtained. Period =", m)
else:
    print("Full period is not obtained")


print("\n(b) First 8 Random Numbers")

numbers = generate_numbers(a, c, m, seed, 8)

print("n       X(n)       R(n)")
for i in range(len(numbers)):
    r = numbers[i] / m
    print(i + 1, "      ", numbers[i], "        ", round(r, 4))


print("\n(c) KS Uniformity Test")

sample = numbers[:5]
sample.sort()

n = len(sample)
d_plus = 0
d_minus = 0

print("i       R(i)       i/n       Difference")

for i in range(n):
    r = sample[i] / m

    d1 = (i + 1) / n - r
    d2 = r - i / n

    if d1 > d_plus:
        d_plus = d1

    if d2 > d_minus:
        d_minus = d2

    print(i + 1, "     ", round(r, 4),
          "     ", round((i + 1) / n, 2))

D = max(d_plus, d_minus)
critical_value = 0.565

print("D+ =", round(d_plus, 4))
print("D- =", round(d_minus, 4))
print("D value =", round(D, 4))
print("Critical value =", critical_value)

if D < critical_value:
    print("Fail to reject H0")
else:
    print("Reject H0")


print("""
(d) Uniformity and dependence
A histogram  test looks at the value one at a time. A simulation might
use three consecutive values of a point, so the relationship
between those values matters .
For RANDU, X(n+1) = 65539 X(n) mod 2^31. Since 65539 = 2^16 + 3, we get
X(n+2) = 6 X(n+1) - 9 X(n) (mod 2^31). This puts the normalized triples on
just 15 parallel planes in the unit cube, leaving most of the cube unsampled.
A test such as the spectral test can pick up this pattern.""")


print("\nRANDU Verification")

modulus = 2 ** 31
x = 1
sequence = []

for i in range(100000):
    x = (65539 * x) % modulus
    sequence.append(x)

valid = True

for i in range(len(sequence) - 2):
    value = (sequence[i + 2] - 6 * sequence[i + 1]
             + 9 * sequence[i]) % modulus

    if value != 0:
        valid = False
        break

print("RANDU recurrence holds:", valid)
