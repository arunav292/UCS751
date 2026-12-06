"""
UCS751 Assignment 1 - Question 4
(a) Petri net for mutual exclusion: 
(b) why Petri nets scale better than DFAs
(c) Rule 90 cellular automaton on 9 cells and double buffering
"""

from collections import deque

PLACES = ["A_idle", "A_cs", "mutex", "B_idle", "B_cs"]
TRANS = ["A_enter", "A_exit", "B_enter", "B_exit"]

PRE = {
    "A_enter": ["A_idle", "mutex"],
    "A_exit": ["A_cs"],
    "B_enter": ["B_idle", "mutex"],
    "B_exit": ["B_cs"],
}
POST = {
    "A_enter": ["A_cs"],
    "A_exit": ["A_idle", "mutex"],
    "B_enter": ["B_cs"],
    "B_exit": ["B_idle", "mutex"],
}
M0 = (1, 0, 1, 1, 0)


def incidence_matrix():
    A = []
    for t in TRANS:
        row = []
        for p in PLACES:
            row.append(POST[t].count(p) - PRE[t].count(p))
        A.append(row)
    return A


def reachable(A):
    pre = [[PRE[t].count(p) for p in PLACES] for t in TRANS]
    seen = {M0}
    q = deque([M0])
    while q:
        M = q.popleft()
        for ti in range(len(TRANS)):
            if all(M[j] >= pre[ti][j] for j in range(len(PLACES))):
                M2 = tuple(M[j] + A[ti][j] for j in range(len(PLACES)))
                if M2 not in seen:
                    seen.add(M2)
                    q.append(M2)
    return seen


def rule90(state, steps):
    n = len(state)
    history = [state[:]]
    cur = state[:]
    for _ in range(steps):
        nxt = [0] * n
        for i in range(n):
            nxt[i] = cur[(i - 1) % n] ^ cur[(i + 1) % n]
        cur = nxt
        history.append(cur[:])
    return history


def q4():
    print("(a) Petri net PN = (P, T, F, W, M0)")
    print("  P  =", PLACES)
    print("  T  =", TRANS)
    F = [(p, t) for t in TRANS for p in PRE[t]] + [(t, p) for t in TRANS for p in POST[t]]
    print("  F  =", F)
    print("  W(f) = 1 for all arcs f in F")
    print("  M0 =", dict(zip(PLACES, M0)))

    A = incidence_matrix()
    print("\n  Incidence matrix A[t][p]:")
    for t, row in zip(TRANS, A):
        print(f"    {t:>8} {row}")

    y = [0, 1, 1, 0, 1]
    Ay = [sum(a * b for a, b in zip(row, y)) for row in A]
    print(f"\n  y = {y} (A_cs, mutex, B_cs) -> A.y = {Ay}")
    print("  Since A.y = 0, y.M = y.M0 = 1 for any reachable marking M.")
    print("  So M(A_cs) + M(mutex) + M(B_cs) = 1.")
    print("  If both A_cs and B_cs had tokens, sum >= 2, which is impossible.")
    print("  Hence Process A and Process B cannot be in their critical sections together.")

    R = reachable(A)
    print("\n  Reachable markings:")
    for M in sorted(R):
        print("   ", M)
    print("  Both critical reachable?", any(M[1] and M[4] for M in R))

    print("\n(b) Why Petri nets scale better than DFAs:")
    print("  A DFA for n processes with k states each can need up to k^n states.")
    print("  A Petri net models each process locally and uses tokens for state and mutex,")
    print("  avoiding an explicit product state for every combination.")

    print("\n(c) Rule 90, 9 cells, periodic boundary:")
    for t, row in enumerate(rule90([0, 0, 0, 0, 1, 0, 0, 0, 0], 3)):
        print(f"    t={t}: {row}")

    bad = [0, 0, 0, 0, 1, 0, 0, 0, 0]
    for i in range(len(bad)):
        bad[i] = bad[(i - 1) % len(bad)] ^ bad[(i + 1) % len(bad)]
    print(f"    in-place t=1: {bad}")
    print("  Synchronous updates need all cells at time t to compute time t+1.")
    print("  Updating in place overwrites old values before neighbors read them,")
    print("  so double buffering (two arrays: read current, write next) is required.")


if __name__ == "__main__":
    q4()