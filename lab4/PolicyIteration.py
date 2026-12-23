import random
import GridWorld as gw


def evaluate(policy, r1, r2):
    rewards = gw.get_rewards(r1,r2)
    values = gw.get_start_values(r1,r2)
    max_change = 1

    while max_change > gw.EPSILON:
        new_values = values.copy()
        max_change = 0
        for state in gw.STATES:
            # move wahda bas, elly el policy 2alet 3aleha
            _,new_values[state] = gw.bellman(state,[policy[state]],values,rewards)
            max_change = max(max_change,abs(new_values[state] - values[state]))
        values = new_values

    return values

def policy_iteration(r1, r2):
    rewards = gw.get_rewards(r1,r2)
    policy = {}
    for state in gw.STATES:
        policy[state] = random.choice(list(gw.MOVES))
    start_policy = policy
    iterations = 0

    while True:
        values = evaluate(policy,r1,r2)
        new_policy = {}
        for state in gw.STATES:
            new_policy[state],_ = gw.bellman(state,gw.MOVES,values,rewards)
        iterations += 1

        # el policy mat8ayaretsh yeb2a weselna lel optimal
        if new_policy == policy:
            return values,policy,iterations,start_policy
        policy = new_policy
