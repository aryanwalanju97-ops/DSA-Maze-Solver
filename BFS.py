from collections import deque

from maze_utils import build_path, open_neighbors


def bfs(maze, start, end, trace=None):
    visited = {start}          # cells already discovered
    parent = {}                # predecessor of each cell, to rebuild the path
    queue = deque([start])     # FIFO queue
    steps = []                 # exploration order for the frontend animation

    def record(current, size_before, found):
        # Save the queue for the step-by-step view
        if trace is not None:
            trace.append({"cell": current, "found": found,
                          "added": list(queue)[size_before:], "items": list(queue)})

    while queue:
        current = queue.popleft()          # the OLDEST discovered cell
        steps.append(current)
        size_before = len(queue)

        if current == end:
            record(current, size_before, True)
            return build_path(parent, start, end), len(steps), steps

        for neighbor in open_neighbors(maze, current):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

        record(current, size_before, False)

    return None, len(steps), steps         # no route between start and end
