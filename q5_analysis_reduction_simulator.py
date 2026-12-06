"""
UCS751 Assignment 2 - Question 5
(a) batch means 95% confidence interval
(b) antithetic variates variance formula
(c) verification vs validation
"""
import math
import random

batch_waits = [3.1, 2.7, 3.4, 2.9, 3.6, 2.8, 3.2, 3.1]
t_val = 2.365


def compute_batch_ci(values, t_crit):
    count = len(values)
    avg = sum(values) / count
    sq_diff_sum = sum((item - avg) ** 2 for item in values)
    sample_sd = math.sqrt(sq_diff_sum / (count - 1))
    half_width = t_crit * sample_sd / math.sqrt(count)
    return avg, sq_diff_sum, sample_sd, half_width


def sample_variance(arr):
    avg = sum(arr) / len(arr)
    return sum((val - avg) ** 2 for val in arr) / (len(arr) - 1)


def compare_antithetic(prng, num_pairs=50000):
    indep_means = []
    anti_means = []

    for _ in range(num_pairs):
        u_a = prng.random()
        u_b = prng.random()
        indep_means.append(0.5 * (math.exp(u_a) + math.exp(u_b)))
        anti_means.append(0.5 * (math.exp(u_a) + math.exp(1.0 - u_a)))

    return sample_variance(indep_means), sample_variance(anti_means)


def solve_q5():
    print("(a) Batch Means 95% Confidence Interval (k = 8)")
    grand_avg, ss_val, sd_val, hw_val = compute_batch_ci(batch_waits, t_val)
    low_bound = grand_avg - hw_val
    high_bound = grand_avg + hw_val

    print(f"  Batch means: {batch_waits}")
    print(f"  Mean = {grand_avg:.4f} min, SS = {ss_val:.4f}, s = {sd_val:.4f}")
    print(f"  Half-width = {t_val} * ({sd_val:.4f} / sqrt(8)) = {hw_val:.4f} min")
    print(f"  95% CI = [{low_bound:.3f}, {high_bound:.3f}] min")

    print("""
(b) Antithetic Variates Proof and Monotonicity Condition
Let X^(1) and X^(2) have common variance sigma^2 and correlation
rho = Corr(X^(1), X^(2)), so Cov(X^(1), X^(2)) = rho * sigma^2.
Then:
  Var[(X^(1) + X^(2)) / 2]
  = (1 / 2^2) * Var(X^(1) + X^(2))
  = (1 / 4) * [Var(X^(1)) + Var(X^(2)) + 2 * Cov(X^(1), X^(2))]
  = (1 / 4) * [sigma^2 + sigma^2 + 2 * rho * sigma^2]
  = (1 / 4) * 2 * sigma^2 * (1 + rho)
  = (sigma^2 / 2) * (1 + rho).

Variance reduction (below sigma^2 / 2) occurs whenever rho < 0. This is
guaranteed when the simulation response function is monotone (either
non-decreasing or non-increasing) in each uniform input and antithetic
pairs (U and 1 - U) are fed to both runs so that one draw is high while
its paired draw is low.""")

    var_ind, var_anti = compare_antithetic(random.Random(102303166))
    print(f"  Empirical check on exp(U): indep pair-mean var = {var_ind:.5f}, antithetic var = {var_anti:.5f}")

    print("""
(c) Verification vs. Validation of a Discrete-Event Simulator
Verification checks that the model is built right—that the code and
logic faithfully match the intended mathematical/conceptual model.
Two verification techniques:
  1. Hand-tracing early events (arrivals, service starts, departures, and
     state variables) step by step and comparing against code output.
  2. Testing against analytical queueing results (such as Little's law or
     steady-state M/M/1 metrics) under controlled parameters.

Validation checks that we built the right model—that the simulator
accurately represents the real-world system for its intended purpose.
Two validation techniques:
  1. Comparing key simulated outputs (like waiting times or utilization)
     against historical/empirical data from the actual system.
  2. Face validity / sensitivity checks with domain experts to confirm
     behavior under extreme or changing inputs makes real-world sense.""")


if __name__ == "__main__":
    solve_q5()