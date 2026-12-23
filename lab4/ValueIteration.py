import GridWorld as gw


def value_iteration(r1, r2):
    rewards = gw.get_rewards(r1,r2)
    values = gw.get_start_values(r1,r2)
    policy = {}
    iterations = 0
    max_change = 1

    while max_change > gw.EPSILON:
        # el gdeed kolo byethseb mn el adeem bas
        new_values = values.copy()
        max_change = 0
        for state in gw.STATES:
            policy[state],new_values[state] = gw.bellman(state,gw.MOVES,values,rewards)
            max_change = max(max_change,abs(new_values[state] - values[state]))
        values = new_values
        iterations += 1

    return values,policy,iterations
