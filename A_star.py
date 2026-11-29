import heapq

from maze_utils import build_path, open_neighbors


def heuristic(cell, end):
    return abs(cell[0] - end[0]) + abs(cell[1] - end[1])


def astar(maze, start, end, trace=None):

    # Priority queue of (f, h, cell). The smallest f always comes out first.
    start_h = heuristic(start, end)
    heap = [(start_h, start_h, start)]
    g_cost = {start: 0}          # best known steps from start to each cell
    parent = {}
    closed = set()               # cells fully processed
    steps = []

    def record(current, f, h, pushed, found):
        # Save the priority queue for the step-by-step view (old, worse entries are left out)
        if trace is not None:
            items = [{"cell": cell, "g": f2 - h2, "h": h2, "f": f2}
                     for f2, h2, cell in sorted(heap)
                     if cell not in closed and f2 - h2 == g_cost[cell]]
            trace.append({"cell": current, "g": g_cost[current], "h": h, "f": f,
                          "pushed": pushed, "found": found, "items": items})

    while heap:
        f, h, current = heapq.heappop(heap)

        if current in closed:    # old, worse entry for a cell we already did
            continue

        closed.add(current)
        steps.append(current)
        pushed = []              # neighbours added to the heap in this step

        if current == end:
            record(current, f, h, pushed, True)
            return build_path(parent, start, end), len(steps), steps

        for neighbor in open_neighbors(maze, current):
            new_g = g_cost[current] + 1

            # Keep this route only if it is better than any found before
            if neighbor not in g_cost or new_g < g_cost[neighbor]:
                g_cost[neighbor] = new_g
                parent[neighbor] = current
                new_h = heuristic(neighbor, end)
                heapq.heappush(heap, (new_g + new_h, new_h, neighbor))
                pushed.append(neighbor)

        record(current, f, h, pushed, False)

    return None, len(steps), steps         # no route between start and end
