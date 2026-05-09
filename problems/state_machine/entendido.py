class State:
    def __init__(self, prod: str, before_dot: list[str], after_dot: list[str], origin: int):
        self.prod: str = prod
        self.before_dot: list[str] = before_dot
        self.after_dot: list[str] = after_dot
        self.origin: int = origin

    def advance(self):
        return State(self.prod, self.before_dot + [self.after_dot[0]], self.after_dot[1:], self.origin)

    def next_symbol(self) -> str | None:
        return self.after_dot[0] if self.after_dot else None

    def is_complete(self) -> bool:
        """Check if the production has been fully processed."""
        return len(self.after_dot) == 0

    def __eq__(self, other) -> bool:
        return (self.prod == other.prod and
                self.before_dot == other.before_dot and
                self.after_dot == other.after_dot and
                self.origin == other.origin)

    def __hash__(self) -> int:
        return hash((self.prod, tuple(self.before_dot), tuple(self.after_dot), self.origin))

    def __str__(self) -> str:
        return f"State(prod={self.prod}, before_dot={self.before_dot}, after_dot={self.after_dot}, origin={self.origin})"


def earley_parser(input_string: str, productions: dict[str, list[str]], s: str, N: set[str], t: set[str]) -> bool:
    n: int = len(input_string)
    charts: list[set[State]] = [set() for i in range(n+1)]
    final_state: State = State("S'", [], list(s), 0)
    charts[0].add(final_state)
    for i in range(n+1):
        changed: bool = True
        while changed:
            changed = False
            current_states: set[State] = charts[i].copy()
            for state in current_states:
                if state.is_complete():
                    size_before: int = len(charts[i])

