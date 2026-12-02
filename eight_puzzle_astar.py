import heapq

start = (1, 2, 3,
         4, 0, 6,
         7, 5, 8)

goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

goal_pos = {v: (i // 3, i % 3) for i, v in enumerate(goal)}


def h(state):
    # Manhattan distance of every tile from its goal square
    dist = 0
    for i, v in enumerate(state):
        if v == 0:
            continue
        r, c = goal_pos[v]
        dist += abs(i // 3 - r) + abs(i % 3 - c)
    return dist


def solvable(state):
    # an 8-puzzle is solvable only when the inversion count is even
    tiles = [v for v in state if v != 0]
    inv = sum(1 for i in range(len(tiles))
              for j in range(i + 1, len(tiles))
              if tiles[i] > tiles[j])
    return inv % 2 == 0


if not solvable(start):
    print("No solution found.")
else:
    pq = [(h(start), 0, start, [])]

    seen = set()

    while pq:

        f, cost, state, path = heapq.heappop(pq)

        if state == goal:
            print("Moves:", len(path))
            print("Path:", path + [state])
            break

        if state in seen:
            continue

        seen.add(state)

        z = state.index(0)

        for j in (z-3, z+3, z-1, z+1):

            if 0 <= j < 9 and (abs(j-z) == 3 or j//3 == z//3):

                new = list(state)

                new[z], new[j] = new[j], new[z]

                new = tuple(new)

                if new not in seen:

                    heapq.heappush(
                        pq,
                        (cost + 1 + h(new), cost + 1, new, path + [state])
                    )

    else:
        print("No solution found.")
