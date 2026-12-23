import random
import ValueIteration as vi
import PolicyIteration as pi

CASES = [(100, 110), (10, 100), (1, 10), (10, 15)]
SYMBOLS = {"UP": "^", "DOWN": "v", "LEFT": "<", "RIGHT": ">"}


def print_values(values):
    for row in range(5):
        print("".join([str(round(values[(row,col)],2)).rjust(9) for col in range(5)]))
    print()

def print_policy(policy):
    for row in range(5):
        line = ""
        for col in range(5):
            if (row,col) in policy:
                line += SYMBOLS[policy[(row,col)]].center(6)
            else:
                line += "EXIT".center(6)
        print(line)
    print()



random.seed(2026)

for r1,r2 in CASES:
    print("R1 =", r1, " R2 =", r2)
    print("**************************************************************")

    values,policy,iterations = vi.value_iteration(r1,r2)
    print("Value Iteration, iterations:", iterations)
    print_values(values)
    print_policy(policy)

    pi_values,pi_policy,iterations,start_policy = pi.policy_iteration(r1,r2)
    print("Policy Iteration, random start policy:")
    print_policy(start_policy)
    print("Policy Iteration, iterations:", iterations)
    print_values(pi_values)
    print_policy(pi_policy)

    print("Same policy:", policy == pi_policy)
    print("\n\n")
