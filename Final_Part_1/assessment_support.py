"""Part 1 support-function shells; practice implementations may be reused."""

from math import isfinite


def tags_for(resource):
    """Return distinct tags; missing or None tags mean an empty set."""
    # TODO: Complete or adapt the corresponding practice helper.
    result = set(resource.get("tags") or [])
    if not result:
        return None
    else:
        return set(result)


def validate_weights(weights):
    """Reject nonnumeric, Boolean, negative or nonfinite weights with ValueError."""
    # TODO: Complete or adapt the corresponding practice helper.
    for w in weights.values():
        if not isinstance(w, (int, float)) or isinstance(w, bool) or w < 0 or not isfinite(w):
            raise ValueError(f"Invalid weight: {w}")
    return True


def require_limit(k):
    """Require a nonnegative integer limit, excluding Booleans; otherwise raise ValueError."""
    # TODO: Complete or adapt the corresponding practice helper.
    if not isinstance(k, int) or isinstance(k, bool) or k < 0:
        raise ValueError(f"Invalid limit: {k}")
    return True


def validate_route_request(graph, start, goal, blocked):
    """Reject unknown endpoints, blocked names or adjacency references with ValueError."""
    # TODO: Complete or adapt the corresponding practice helper.
    if start not in graph:
        raise ValueError(f"Unknown start: {start}")
    if goal not in graph:
        raise ValueError(f"Unknown goal: {goal}")
    if blocked and start in blocked:
        raise ValueError(f"Start is blocked: {start}")
    if blocked and goal in blocked:
        raise ValueError(f"Goal is blocked: {goal}")
    for node, neighbors in graph.items():
        for neighbor in neighbors:
            if neighbor not in graph:
                raise ValueError(f"Unknown adjacency reference: {neighbor}")
    return True