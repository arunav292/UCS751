"""
UCS751 Assignment 2 - Question 4
(a) Moore machine for a Rs 20 parking ticket machine 
(b) Petri net behavioural properties
(c) one Nagel-Schreckenberg update step
"""
ticket_states = [0, 5, 10, 15, 20, 25]
accepted_coins = [5, 10]
done_states = {20, 25}

state_outputs = {
    0: "no pass, no change",
    5: "no pass, no change",
    10: "no pass, no change",
    15: "no pass, no change",
    20: "issue pass",
    25: "issue pass + Rs 5 change",
}

road_len = 12
max_speed = 4


def next_machine_state(curr_state, coin_val):
    base = 0 if curr_state in done_states else curr_state
    return base + coin_val


def trace_coins(coin_seq):
    curr = 0
    path = [curr]
    for c in coin_seq:
        curr = next_machine_state(curr, c)
        path.append(curr)
    return path


def step_traffic(positions, speeds, dawdle_flags):
    count = len(positions)
    empty_gaps = []
    for idx in range(count):
        nxt_idx = (idx + 1) % count
        gap = (positions[nxt_idx] - positions[idx] - 1) % road_len
        empty_gaps.append(gap)

    after_accel = [min(spd + 1, max_speed) for spd in speeds]
    after_brake = [min(spd, gp) for spd, gp in zip(after_accel, empty_gaps)]
    after_rand = []
    for spd, dawdle in zip(after_brake, dawdle_flags):
        if dawdle:
            after_rand.append(max(spd - 1, 0))
        else:
            after_rand.append(spd)

    moved_pos = [(pos + spd) % road_len for pos, spd in zip(positions, after_rand)]
    return empty_gaps, after_accel, after_brake, after_rand, moved_pos


def format_lane(positions, speeds):
    lane = ["."] * road_len
    for pos, spd in zip(positions, speeds):
        lane[pos] = str(spd)
    return " ".join(lane)


def solve_q4():
    print("(a) Moore Machine for Rs 20 Parking Ticket Machine")
    print("  States Q = {q0, q5, q10, q15, q20, q25}, start = q0, accepting F = {q20, q25}")
    print("  Input alphabet Sigma = {5, 10}, output alphabet Gamma = {no pass, pass, pass + Rs 5 change}")
    print("  State   | +Rs 5 | +Rs 10 | Output")
    for st in ticket_states:
        tag = ("->*" if st in done_states else "-> ") if st == 0 else (" * " if st in done_states else "   ")
        s5 = f"q{next_machine_state(st, 5)}"
        s10 = f"q{next_machine_state(st, 10)}"
        print(f"  {tag}q{st:<2} | {s5:<5} | {s10:<6} | {state_outputs[st]}")

    for sample_coins in ([10, 10], [5, 5, 10], [5, 10, 10], [10, 5, 10, 5]):
        seq_states = trace_coins(sample_coins)
        arrow_path = " -> ".join(f"q{s}" for s in seq_states)
        print(f"  Coins {sample_coins}: {arrow_path} => {state_outputs[seq_states[-1]]}")

    print("""
(b) Petri Net Behavioural Properties and Relations
(i) k-Boundedness and Safeness: A place is k-bounded if no reachable marking
    puts more than k tokens in it. A Petri net is safe (1-bounded) when every
    place holds at most 1 token across all reachable markings.
(ii) Liveness: A transition is live if from every reachable marking there is
     some firing sequence that can eventually enable and fire it. A net is
     live if all its transitions are live.
(iii) Deadlock: A deadlock marking is a reachable marking with zero enabled
      transitions. A net can be deadlock-free overall even if some transition
      becomes dead after a point, as long as at least one transition stays
      firable.

Concurrency vs Conflict: Concurrent transitions have sufficient tokens to fire
independently in either order without disabling each other. Conflicting
transitions compete for shared input tokens so firing one removes tokens
needed by another (for instance, two processes competing for one mutex).""")

    print("\n(c) Nagel-Schreckenberg Step (L = 12, v_max = 4, p = 0.25)")
    init_pos = [1, 5, 9]
    init_vel = [3, 2, 4]
    dawdle_mask = [False, True, False]

    gaps, v_acc, v_brk, v_rnd, next_pos = step_traffic(init_pos, init_vel, dawdle_mask)
    print("  Veh | Pos | Vel | Gap | Accel | Brake | Rand | NextPos")
    for idx in range(len(init_pos)):
        print(
            f"   {idx + 1}  | {init_pos[idx]:3d} | {init_vel[idx]:3d} | {gaps[idx]:3d} | "
            f"  {v_acc[idx]:3d} |   {v_brk[idx]:3d} |  {v_rnd[idx]:3d} |   {next_pos[idx]:3d}"
        )

    print("  Indices : " + " ".join(f"{c % 10}" for c in range(road_len)) + "  (10, 11 shown as 0, 1)")
    print("  Before  : " + format_lane(init_pos, init_vel))
    print("  After   : " + format_lane(next_pos, v_rnd))

    print("""
Why randomisation causes phantom jams: Random braking drops a vehicle's
speed even when open road is ahead. Followers behind that slower vehicle
then have to brake to avoid colliding, so the slow-down wave propagates
backward along the lane and creates stop and go congestion with no
obstacle or bottleneck present.""")


if __name__ == "__main__":
    solve_q