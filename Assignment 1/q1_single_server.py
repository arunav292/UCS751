"""
UCS751: Modeling and Simulation - Assignment 1
Code solutions for Questions 1 
Discrete-event simulation of a single-server FIFO queue (bank teller).

(a) hand-simulation table
(b) average wait, P(wait), average time in system, utilisation
(c) why mean queue length must be time-weighted
"""

iat = [0, 3, 2, 5, 1, 4, 6, 2]
service = [4, 5, 3, 2, 6, 3, 4, 3]

n = len(service)

arrival = 0
previous_end = 0
rows = []

for i in range(n):

    if i == 0:
        arrival = 0
    else:
        arrival = arrival + iat[i]

    start = max(arrival, previous_end)
    end = start + service[i]

    wait = start - arrival
    time_in_system = end - arrival
    idle = start - previous_end

    rows.append([i + 1, arrival, service[i], start,
                 end, wait, time_in_system, idle])

    previous_end = end


print("Q1: Single Server Queue")
print("-" * 65)
print("Cust  Arrival  Service  Start  End  Wait  InSystem  Idle")

for r in rows:
    print(f"{r[0]:4}  {r[1]:7}  {r[2]:7}  {r[3]:5}  "
          f"{r[4]:3}  {r[5]:4}  {r[6]:8}  {r[7]:4}")


total_wait = sum(r[5] for r in rows)
total_system = sum(r[6] for r in rows)
total_service = sum(service)

customers_waiting = sum(1 for r in rows if r[5] > 0)

total_time = rows[-1][4]
average_wait = total_wait / n
average_system = total_system / n
probability_wait = customers_waiting / n
utilisation = total_service / total_time

print("\nPerformance Measures")
print("-" * 40)

print("Average waiting time:", round(average_wait, 3))
print("Probability of waiting:", round(probability_wait, 3))
print("Average time in system:", round(average_system, 3))
print("Server utilisation:", round(utilisation, 3))

events = []

for r in rows:
    if r[5] > 0:
        events.append((r[1], 1))
        events.append((r[3], -1))

events.sort()

queue = 0
area = 0
last_time = 0

for time, change in events:
    area = area + queue * (time - last_time)
    queue = queue + change
    last_time = time

average_queue = area / total_time

print("\nQueue Length")
print("-" * 40)
print("Total queue area:", area)
print("Average queue length:", round(average_queue, 3))

    print("""
Q(t) is the number of customers waiting at time t. Between events, that
number stays the same. Multiply each queue length by the time it lasted, add
those products, and divide by the total run time T.
For example, a queue of 3 that lasts 10 minutes adds 30 customer-minutes. A
queue of 3 that lasts 1 minute adds 3. An average over event times would give
both intervals the same weight. For average waiting time, each customer
contributes one wait, so a simple average works.""")
