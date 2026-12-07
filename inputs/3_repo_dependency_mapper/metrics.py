class MetricsCollector:
    def __init__(self) -> None:
        self.events: list[tuple[str, str]] = []

    def record(self, kind: str, name: str) -> None:
        self.events.append((kind, name))

