"""
UCS751 Assignment 2 - Question 1
(M, N) periodic review inventory system, M = 12, N = 4, lost sales.

(a) 12-day simulation table
(b) average ending inventory, service level, total cost
(c) disadvantages vs inherent limitations of simulation
"""
M = 12
N = 4
inv_start = 12

demands = [4, 2, 3, 2, 3, 4, 1, 2, 5, 3, 2, 1]
lead_times = {4: 1, 8: 2, 12: 0}

c_order = 120
c_hold = 3
c_short = 25


def run_sim():
    on_hand = inv_start
    arrivals = {}
    records = []

    for d_idx in range(len(demands)):
        day = d_idx + 1
        rec_qty = arrivals.pop(day, 0)
        beg_inv = on_hand + rec_qty
        dem = demands[d_idx]

        if beg_inv >= dem:
            end_inv = beg_inv - dem
            lost = 0
        else:
            end_inv = 0
            lost = dem - beg_inv

        order_qty = None
        lt = None
        due_day = None

        if day % N == 0:
            pipeline = sum(arrivals.values())
            order_qty = M - end_inv - pipeline
            lt = lead_times[day]
            due_day = day + lt + 1
            arrivals[due_day] = arrivals.get(due_day, 0) + order_qty

        records.append({
            "day": day,
            "rec": rec_qty,
            "beg": beg_inv,
            "dem": dem,
            "end": end_inv,
            "lost": lost,
            "qty": order_qty,
            "lt": lt,
            "due": due_day,
        })
        on_hand = end_inv

    return records


def main():
    recs = run_sim()
    num_days = len(demands)

    print("Day | Recv | Beg | Dem | End | Lost | OrdQty | Lead | ArrDay")
    print("-" * 62)
    for r in recs:
        rec_s = str(r["rec"]) if r["rec"] > 0 else "-"
        qty_s = str(r["qty"]) if r["qty"] is not None else "-"
        lt_s = str(r["lt"]) if r["lt"] is not None else "-"
        due_s = str(r["due"]) if r["due"] is not None else "-"
        print(
            f"{r['day']:3d} | {rec_s:>4} | {r['beg']:3d} | {r['dem']:3d} | "
            f"{r['end']:3d} | {r['lost']:4d} | {qty_s:>6} | {lt_s:>4} | {due_s:>6}"
        )

    sum_end = sum(r["end"] for r in recs)
    sum_lost = sum(r["lost"] for r in recs)
    sum_dem = sum(demands)
    filled = sum_dem - sum_lost
    num_orders = sum(1 for r in recs if r["qty"] is not None)

    avg_end = sum_end / num_days
    svc_level = filled / sum_dem

    ord_cost = num_orders * c_order
    hold_cost = sum_end * c_hold
    short_cost = sum_lost * c_short
    total_cost = ord_cost + hold_cost + short_cost

    print("\nSummary Metrics:")
    print(f"Average ending inventory: {sum_end} / {num_days} = {avg_end:.2f}")
    print(f"Service level: {filled} / {sum_dem} = {svc_level:.4f} ({svc_level * 100:.2f}%)")
    print(f"Ordering cost ({num_orders} orders x {c_order}): Rs {ord_cost}")
    print(f"Holding cost ({sum_end} unit-days x {c_hold}): Rs {hold_cost}")
    print(f"Shortage cost ({sum_lost} lost units x {c_short}): Rs {short_cost}")
    print(f"Total 12-day cost: Rs {total_cost}")

    print("""
Disadvantages vs Inherent Limitations of Simulation:
Disadvantages are practical trade-offs in how we apply simulation: it can take
significant effort to build and validate a model, compute time adds up across
many runs, and simulation evaluates candidate policies rather than directly
solving for an optimal one.

Inherent limitations come from the nature of stochastic simulation itself:
outputs are statistical estimates with sampling noise (requiring enough
replications or batches for confidence intervals), and results are only as
faithful as the input distributions and structural assumptions fed into the
model.""")


if __name__ == "__main__":
    main()