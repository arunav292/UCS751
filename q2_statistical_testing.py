"""
UCS751 Assignment 2 - Question 2
Statistical tests on  pseudo-random numbers.

(a) chi-square uniformity test with 4 classes
(b) runs up and down test for independence
(c) why passing does not prove randomness
"""

import math

sample = [
    0.32, 0.58, 0.74, 0.89, 0.45,
    0.61, 0.23, 0.14, 0.67, 0.82,
    0.91, 0.50, 0.38, 0.71, 0.85,
    0.42, 0.19, 0.63, 0.77, 0.28,
]

crit_chi = 7.815
crit_z = 1.96


def calc_chi_square(vals, num_bins):
    size = len(vals)
    exp_count = size / num_bins
    bins = [[] for _ in range(num_bins)]

    for val in vals:
        idx = int(val * num_bins)
        if idx >= num_bins:
            idx = num_bins - 1
        bins[idx].append(val)

    chi_terms = []
    for bucket in bins:
        obs = len(bucket)
        chi_terms.append(((obs - exp_count) ** 2) / exp_count)

    return bins, exp_count, chi_terms, sum(chi_terms)


def calc_runs(vals):
    dir_seq = []
    for idx in range(len(vals) - 1):
        if vals[idx + 1] > vals[idx]:
            dir_seq.append("+")
        elif vals[idx + 1] < vals[idx]:
            dir_seq.append("-")

    run_list = []
    for sign in dir_seq:
        if len(run_list) > 0 and run_list[-1][0] == sign:
            run_list[-1] = run_list[-1] + sign
        else:
            run_list.append(sign)

    return dir_seq, run_list


def run_q2():
    print("(a) Chi-Square Uniformity Test")
    print("H0: Sequence follows Uniform(0, 1) | H1: Sequence does not follow Uniform(0, 1)")

    bins, exp_c, terms, stat_chi = calc_chi_square(sample, 4)
    edges = [(0.0, 0.25), (0.25, 0.50), (0.50, 0.75), (0.75, 1.0)]

    for idx, ((lo, hi), bucket, term) in enumerate(zip(edges, bins, terms)):
        right_bracket = "]" if idx == len(edges) - 1 else ")"
        print(
            f"  [{lo:.2f}, {hi:.2f}{right_bracket} -> O={len(bucket)}, "
            f"E={exp_c:.1f}, term={term:.4f}, items={bucket}"
        )

    print(f"  chi0^2 = {stat_chi:.4f} (critical value = {crit_chi})")
    if stat_chi < crit_chi:
        print("  Decision: Fail to reject H0; no significant departure from uniformity.")
    else:
        print("  Decision: Reject H0; evidence against uniformity.")

    print("\n(b) Runs Up and Down Independence Test")
    print("H0: Observations are mutually independent | H1: Observations are not independent")

    signs, runs = calc_runs(sample)
    total_n = len(sample)
    num_runs = len(runs)

    mean_runs = (2 * total_n - 1) / 3
    var_runs = (16 * total_n - 29) / 90
    std_runs = math.sqrt(var_runs)
    z_stat = (num_runs - mean_runs) / std_runs

    print("  Signs:", " ".join(signs))
    print("  Runs :", " ".join(runs))
    print(f"  Total runs a = {num_runs}")
    print(f"  Expected runs mu_a = {mean_runs:.4f}")
    print(f"  Variance var_a = {var_runs:.4f}, Std dev = {std_runs:.4f}")
    print(f"  Z0 = {z_stat:.4f} (critical |z| = {crit_z})")

    if abs(z_stat) < crit_z:
        print("  Decision: Fail to reject H0; independence is not contradicted by this test.")
    else:
        print("  Decision: Reject H0; significant deviation from independence.")

    print("""
(c) Why Passing These Tests Does Not Prove True Randomness & MT19937 vs LCG
Failing to reject H0 only shows that no violation showed up under these two
checks on a short sample of 20 numbers. A deterministic generator can still
fail higher-dimensional lattice checks, lag correlations, or spectral tests,
and sample size 20 has limited statistical power.

Compared with a classic LCG, MT19937 provides a vastly longer period
(2^19937 - 1 instead of being capped by a small modulus m) and stronger
equidistribution across high dimensions, while both remain deterministic given
a seed.""")


if __name__ == "__main__":
    run_q2()