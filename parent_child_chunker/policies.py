class DefaultSizingPolicy:
    def __init__(self, min_chars: int, max_chars: int):
        self.min_chars = min_chars
        self.max_chars = max_chars

    def should_merge(self, text: str) -> bool:
        return len(text) < self.min_chars

    def should_split(self, text: str) -> bool:
        return len(text) > self.max_chars
