"""
UCS751 Assignment 2 - Question 3
Special and transformation methods with U = {0.25, 0.60, 0.45, 0.72, 0.90, 0.55}

(a) Box-Muller normal variates 
(b) Poisson variate with alpha = 1.5
(c) Weibull inverse transform and Erlang-k by convolution
"""
import math
import random

stream_u = [0.25, 0.60, 0.45, 0.72, 0.90, 0.55]


def bm_pair(first_u, second_u):
    mag = math.sqrt(-2.0 * math.log(first_u))
    angle = 2.0 * math.pi * second_u
    return mag * math.cos(angle), mag * math.sin(angle)


def sample_poisson(rate_param, u_list):
    cutoff = math.exp(-rate_param)
    running_prod = 1.0
    events = 0
    history = []

    for u_val in u_list:
        running_prod *= u_val
        below = running_prod < cutoff
        history.append((events, u_val, running_prod, below))
        if below:
            return events, history
        events += 1

    raise ValueError("Insufficient uniform draws before crossing threshold")


def weibull_variate(u_val, scale_a, shape_b):
    return scale_a * ((-math.log(1.0 - u_val)) ** (1.0 / shape_b))


def erlang_variate(phase_rate, u_draws):
    mult = 1.0
    for u_val in u_draws:
        mult *= u_val
    return -math.log(mult) / phase_rate


def solve_q3():
    print("(a) Box-Muller Normal Variates & Scaling")
    u_first = stream_u[0]
    u_second = stream_u[1]
    z_one, z_two = bm_pair(u_first, u_second)

    target_mean = 50.0
    target_std = math.sqrt(64.0)
    x_one = target_mean + target_std * z_one
    x_two = target_mean + target_std * z_two

    print(f"  Inputs U(1) = {u_first}, U(2) = {u_second}")
    print(f"  Standard normal: Z1 = {z_one:.4f}, Z2 = {z_two:.4f}")
    print(f"  Scaled N(50, 64) (mean={target_mean:.0f}, sd={target_std:.0f}): X1 = {x_one:.2f}, X2 = {x_two:.2f}")

    print("\n(b) Poisson Variate Generation")
    alpha_rate = 1.5
    thresh = math.exp(-alpha_rate)
    count_n, log_rows = sample_poisson(alpha_rate, stream_u[2:])
    print(f"  Mean rate alpha = {alpha_rate}, e^(-1.5) = {thresh:.4f}")
    for step_num, u_val, prod_val, crossed in log_rows:
        tag = "stop (prod < e^-1.5)" if crossed else "keep going (prod >= e^-1.5)"
        print(f"  n={step_num}, U({step_num + 3})={u_val:.2f}, prod={prod_val:.4f} -> {tag}")
    print(f"  Arrivals in one hour N = {count_n}")

    print("""
(c) Weibull Inverse Transform & Erlang-k via Convolution
Weibull CDF is F(x) = 1 - exp(-(x / alpha)^beta).
Set F(X) = U -> 1 - exp(-(X / alpha)^beta) = U
-> exp(-(X / alpha)^beta) = 1 - U
-> -(X / alpha)^beta = ln(1 - U)
-> (X / alpha)^beta = -ln(1 - U)
-> X = alpha * (-ln(1 - U))^(1 / beta).

Erlang-k convolution: A sum of k independent exponential phases with rate
lambda has total duration S = sum_{i=1..k} (-(1/lambda) * ln(U_i)) =
-(1/lambda) * sum_{i=1..k} ln(U_i). Using ln(a) + ln(b) = ln(a*b), the
sum of logs becomes the log of the product, giving
S = -(1/lambda) * ln(U_1 * U_2 * ... * U_k) with a single logarithm.""")

    w_sample = weibull_variate(0.35, 2.0, 1.5)
    print(f"  Weibull check (alpha=2.0, beta=1.5, U=0.35): X = {w_sample:.4f}")

    prng = random.Random(102303166)
    k_val = 3
    lam_val = 2.0
    n_sims = 60000
    draws = [erlang_variate(lam_val, [prng.random() for _ in range(k_val)]) for _ in range(n_sims)]
    emp_mean = sum(draws) / n_sims
    print(f"  Erlang-k check (k={k_val}, lambda={lam_val}): simulated mean = {emp_mean:.4f}, exact mean = {k_val / lam_val:.4f}")


if __name__ == "__main__":
    solve_q3()