
from heapq import heappush, heappop

START = (1, 2, 3,
         4, 0, 6,
         7, 5, 8)

GOAL = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)


def manhattan(state):
    distance = 0
    for index, tile in enumerate(state):
        if tile == 0:
            continue
        goal_index = GOAL.index(tile)
        row, col = divmod(index, 3)
        goal_row, goal_col = divmod(goal_index, 3)
        distance += abs(row - goal_row) + abs(col - goal_col)
    return distance


def neighbors(state):
    zero = state.index(0)
    row, col = divmod(zero, 3)
    moves = []
    directions = [(-1, 0, "Up"), (1, 0, "Down"),
                  (0, -1, "Left"), (0, 1, "Right")]

    for dr, dc, name in directions:
        new_row, new_col = row + dr, col + dc
        if 0 <= new_row < 3 and 0 <= new_col < 3:
            new_index = new_row * 3 + new_col
            new_state = list(state)
            new_state[zero], new_state[new_index] = new_state[new_index], new_state[zero]
            moves.append((tuple(new_state), name))
    return moves


def a_star(start, goal):
    frontier = []
    heappush(frontier, (manhattan(start), 0, start))
    came_from = {start: (None, None)}
    g_cost = {start: 0}
    expanded = 0

    while frontier:
        f, current_g, current = heappop(frontier)

        if current_g != g_cost[current]:
            continue

        expanded += 1

        if current == goal:
            states, actions = [], []
            node = current

            while node is not None:
                previous, action = came_from[node]
                states.append(node)
                if action is not None:
                    actions.append(action)
                node = previous

            return states[::-1], actions[::-1], expanded

        for next_state, action in neighbors(current):
            tentative_g = current_g + 1

            if tentative_g < g_cost.get(next_state, float("inf")):
                g_cost[next_state] = tentative_g
                came_from[next_state] = (current, action)
                heappush(frontier, (tentative_g + manhattan(next_state),
                                    tentative_g, next_state))

    return None, None, expanded


def show(state):
    for row in range(3):
        print(" ".join("_" if x == 0 else str(x)
                       for x in state[row * 3:(row + 1) * 3]))


if __name__ == "__main__":
    states, actions, expanded = a_star(START, GOAL)

    print("A* SEARCH - 8 PUZZLE")
    print("Initial state:")
    show(START)

    print("\nGoal state:")
    show(GOAL)

    print("\nMoves:", " -> ".join(actions) if actions else "Already at goal")
    print("Number of moves:", len(actions))
    print("States expanded:", expanded)

    print("\nSolution path:")
    for step, state in enumerate(states):
        print(f"Step {step}:")
        show(state)
