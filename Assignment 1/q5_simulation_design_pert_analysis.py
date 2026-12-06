"""
UCS751 Assignment 1 - Question 5
(a) number of runs for a given precision and square-root law
(b) terminating vs steady state, replication deletion vs batch means
(c) PERT merge event bias, Monte Carlo, common random numbers
"""

import math
import random


def q5():
    s = 620
    E = 80
    z = 1.96
    n_exact = (z * s / E) ** 2
    n_runs = math.ceil(n_exact)
    print(f"(a) n = {n_exact:.2f} -> {n_runs} runs total, extra beyond 40 = {max(0, n_runs - 40)}")
    print("""
(a) Square-root law
The half-width E scales as 1 / sqrt(n), so cutting E in half (from 80 to
40) multiplies the required sample size by 2^2 = 4. More precision requires
quadrupling the number of runs.""")

    print("""
(b) Terminating and steady-state simulations
A bank-day simulation ends at closing time. Run it several times with
independent random draws to see how the results vary from day to day.
For a factory that runs continuously, the goal is to estimate long-run
behavior. If the model starts empty, the first few observations can be
unusually low. Drop a warm-up period before taking averages.
Replication-deletion means running the model several times, dropping the
warm-up from each run, and using one mean per run for the t-interval. Batch
means uses one long run, drops the warm-up once, and splits the rest into
batches. Use batches long enough that their means are roughly independent.
Short batches can give a confidence interval that is too narrow.""")

    rng = random.Random(7)

    def tri(a, mode, b):
        return rng.triangular(a, b, mode)

    def mean_tri(a, mode, b):
        return (a + mode + b) / 3

    p1_mean = mean_tri(3, 5, 9) + mean_tri(4, 6, 10)
    p2_mean = mean_tri(2, 7, 12) + mean_tri(3, 5, 8)
    pert_time = max(p1_mean, p2_mean)

    reps_pert = 200000
    max_sum = 0.0
    for _ in range(reps_pert):
        t1 = tri(3, 5, 9) + tri(4, 6, 10)
        t2 = tri(2, 7, 12) + tri(3, 5, 8)
        max_sum += max(t1, t2)

    print(f"(c) PERT = {pert_time:.3f}, MC E[max] = {max_sum / reps_pert:.3f}")

    def simulate(policy, demand_rng, lead_rng, days=200):
        s_low, S_high = policy
        inv = S_high
        on_order = 0
        arrive_day = None
        total_cost = 0.0
        for day in range(days):
            if arrive_day == day:
                inv += on_order
                on_order = 0
                arrive_day = None
            demand = demand_rng.randint(0, 10)
            shortage = max(0, demand - inv)
            inv = max(0, inv - demand)
            total_cost += 1.0 * inv + 8.0 * shortage
            if inv <= s_low and on_order == 0:
                on_order = S_high - inv
                arrive_day = day + lead_rng.randint(1, 4)
                total_cost += 20.0
        return total_cost / days

    pol_a = (20, 60)
    pol_b = (25, 70)
    reps = 400

    diffs_ind = []
    diffs_crn = []
    for r in range(reps):
        ca_crn = simulate(pol_a, random.Random(1000 + r), random.Random(5000 + r))
        cb_crn = simulate(pol_b, random.Random(1000 + r), random.Random(5000 + r))
        diffs_crn.append(ca_crn - cb_crn)

        ca_ind = simulate(pol_a, random.Random(1000 + r), random.Random(5000 + r))
        cb_ind = simulate(pol_b, random.Random(90000 + r), random.Random(95000 + r))
        diffs_ind.append(ca_ind - cb_ind)

    mean_ind = sum(diffs_ind) / reps
    var_ind = sum((d - mean_ind) ** 2 for d in diffs_ind) / (reps - 1)
    mean_crn = sum(diffs_crn) / reps
    var_crn = sum((d - mean_crn) ** 2 for d in diffs_crn) / (reps - 1)

    print(f"Indep diff: {mean_ind:.3f} (var {var_ind:.3f}) | CRN diff: {mean_crn:.3f} (var {var_crn:.3f}) | Var red: {100 * (1 - var_crn / var_ind):.1f}%")
    print("""
(c) Merge-event bias and CRN
Classical PERT plugs expected activity times into max(), which ignores
path variability and underestimates completion time because
E[max(X, Y)] >= max(E[X], E[Y]). Monte Carlo simulates full path durations
on each trial and takes max per run, avoiding that bias. When comparing
two (s, S) inventory policies, CRN needs dedicated random streams per
source (demand vs lead time) with matching seeds across policies so both
see the same random inputs without getting out of sync if one policy
orders more often.""")


if __name__ == "__main__":
    q5()