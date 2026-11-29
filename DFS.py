from maze_utils import build_path, open_neighbors


def dfs(maze, start, end, trace=None):
    visited = set()              # cells already visited
    parent = {}                  # who we came from, to rebuild the path
    stack = [(start, None)]      # LIFO stack of (cell, came_from)
    steps = []

    def record(current, came_from, size_before, found):
        # Save the stack for the step-by-step view
        if trace is not None:
            trace.append({
                "cell": current, "from": came_from, "found": found,
                "added": [cell for cell, _ in stack[size_before:]],
                "items": [{"cell": cell, "stale": cell in visited} for cell, _ in stack],
            })

    while stack:
        current, came_from = stack.pop()   # the NEWEST item: this is what makes DFS go deep first

        if current in visited:             # may have been pushed twice, skip repeats
            continue

        visited.add(current)
        parent[current] = came_from
        steps.append(current)
        size_before = len(stack)

        if current == end:
            record(current, came_from, size_before, True)
            return build_path(parent, start, end), len(steps), steps

        # reversed() so the first direction (up) is explored first
        for neighbor in reversed(list(open_neighbors(maze, current))):
            if neighbor not in visited:
                stack.append((neighbor, current))

        record(current, came_from, size_before, False)

    return None, len(steps), steps         # no route between start and end
