GAMMA = 0.95
EPSILON = 1e-6

GRID = [["R1", 1, 0, -1, "R2"],
        [  2 , 1, 0, -1,  -2 ],
        [  2 , 1, 0, -1,  -2 ],
        [  2 , 1, 0, -1,  -2 ],
        [  2 , 1, 0, -1,  -2 ]]

MOVES = {"UP":    (-1, 0),
         "DOWN":  ( 1, 0),
         "LEFT":  ( 0,-1),
         "RIGHT": ( 0, 1)
        }

# kol el states ma 3ada el terminals
STATES = []
for row in range(5):
    for col in range(5):
        if (row,col) != (0,0) and (row,col) != (0,4):
            STATES.append((row,col))


def get_rewards(r1, r2):
    rewards = {(0,0): r1, (0,4): r2}
    for row,col in STATES:
        rewards[(row,col)] = GRID[row][col]
    return rewards

def get_start_values(r1, r2):
    # kolo be zero ma 3ada el terminals
    values = {(0,0): r1, (0,4): r2}
    for state in STATES:
        values[state] = 0
    return values

def get_neighbour(state, move):
    row,col = state
    r,c = MOVES[move]
    new_row = row + r
    new_col = col + c
    if 0 <= new_row < 5 and 0 <= new_col < 5:
        return (new_row,new_col)
    # 5abat fe el wall fa yefdal makano
    return state

def bellman(state, moves, values, rewards):
    # max( R + gamma * sum(P * V(neighbour)) )
    best_move = None
    max_value = float("-inf")
    for move in moves:
        total = 0
        for direction in MOVES:
            if direction == move:
                total += 0.7 * values[get_neighbour(state,direction)]
            else:
                total += 0.1 * values[get_neighbour(state,direction)]
        value = rewards[state] + GAMMA * total

        # el 1e-9 3lshan law fe tie yakhod 2awel move dayman
        if value > max_value + 1e-9:
            max_value = value
            best_move = move
    return best_move,max_value
