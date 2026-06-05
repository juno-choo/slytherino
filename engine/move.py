# Allocate fixed slots for memory efficiency, since we might have millions of moves
@dataclass(slots=True)
# We want to keep Move as lightweight as possible, essentially a dumb data packet. It has no legality, just instruction
class Move:
    from_sq: int
    to_sq: int

