"""
UCS751 Assignment 1 - Question 3
Non-uniform random variate generation with U = {0.20, 0.75, 0.40, 0.85, 0.15}

(a) inverse transform - exponential, mean 5
(b) composition - 65% U[2,6], 35% exponential mean 10
(c) acceptance-rejection for f(x) = 3x^2 on [0,1]
"""


import math
import random


def exp_inverse(u, mean):
    return -mean * math.log(1 - u)


def composition(u_select, u_value):
    if u_select <= 0.65:
        return 2 + 4 * u_value
    return exp_inverse(u_value, 10)


def accept_reject_3x2(rng):
    used = 0
    while True:
        y = rng.random()
        v = rng.random()
        used += 2
        if v <= y * y:
            return y, used


def q3():
    print(" Non-uniform variates")
    U = [0.20, 0.75, 0.40, 0.85, 0.15]

    print(" Exponential, mean 5:")
    for i in range(3):
        print(f"    U={U[i]:.2f} -> {exp_inverse(U[i], 5):.4f}")

    print(" Composition (65% U[2,6], 35% Exp(10)):")
    print(f"    U4={U[3]}, U5={U[4]} -> {composition(U[3], U[4]):.4f}")

    print(" Acceptance-rejection, f(x)=3x^2:")

    print("  Algorithm:")
    print("   1. generate Y ~ U(0,1) and U ~ U(0,1)")
    print("   2. if U <= f(Y)/(c g(Y)) = Y^2, accept X = Y")
    print("   3. otherwise reject and go to step 1")
    print(f"  P(accept) = 1/c = {1 / c:.4f}")
    print(f"  Expected iterations per variate = c = {c:.0f}")
    print(f"  Each iteration uses 2 uniforms -> expected uniforms = 2c = {2 * c:.0f}")
    rng = random.Random(42)
    n = 100000
    xs = []
    used = 0
    for _ in range(n):
        x, u = accept_reject_3x2(rng)
        xs.append(x)
        used += u
    print(f"    mean = {sum(xs) / n:.4f}, avg uniforms = {used / n:.3f}")


if __name__ == "__main__":
    q3()