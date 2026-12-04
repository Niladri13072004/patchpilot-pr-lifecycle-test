def cartons_for(count: int, capacity: int) -> int:
    """Return how many cartons hold a nonnegative quantity."""
    return (count - 1) // capacity + 1
