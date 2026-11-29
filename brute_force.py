from maze_utils import open_neighbors

MAX_MOVES = 6000   # cap on recorded moves, keeps the website reply small


def brute_force(maze, start, end, max_calls=300000, max_steps=4000, moves=None):
 
    path = []                # the route being explored right now
    best_path = None
    visited = set()          # cells in the current path (prevents cycles)
    steps = []
    explored_count = 0
    aborted = False

    def note(kind, cell):
        # Record a move for the step-by-step view
        if moves is not None and len(moves) < MAX_MOVES:
            moves.append((kind, cell, list(path)))

    def leave(current):
        # Backtrack: undo this step before exploring another route
        path.pop()
        visited.remove(current)
        if path:
            note("back", path[-1])

    def explore(current):
        nonlocal best_path, explored_count, aborted

        # Safety limit: brute force grows exponentially
        if aborted:
            return
        if explored_count >= max_calls:
            aborted = True
            return

        explored_count += 1

        if current in visited:
            return

        visited.add(current)
        path.append(current)
        if len(steps) < max_steps:
            steps.append(current)
        note("visit", current)

        # At the end: keep the route if it is the shortest so far, then backtrack
        if current == end:
            if best_path is None or len(path) < len(best_path):
                best_path = path.copy()
            leave(current)
            return

        for neighbor in open_neighbors(maze, current):
            explore(neighbor)

        leave(current)

    explore(start)
    return best_path, explored_count, steps, aborted
