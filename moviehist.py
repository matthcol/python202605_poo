# module moviehist


class Movie:
    """Represents a cinema movie with its main characteristicts.

    Example:
        movie = Movie('E.T.', 1982, duration=125)
    """

    def __init__(self, title: str, year: int, duration: int | None = None, synopsis: str | None = None):
        self.title = title
        self.year = year
        self.duration = duration
        self.synopsis = synopsis

    def __repr__(self):
        parts = [f"Movie(title={self.title!r}, year={self.year!r}"]
        if self.duration is not None:
            parts.append(f", duration={self.duration!r}")
        parts.append(")")
        return "".join(parts)

    def __str__(self):
        return f"{self.title} ({self.year})"

    def __eq__(self, other):
        if not isinstance(other, Movie):
            return NotImplemented
        return self.title == other.title and self.year == other.year and self.duration == other.duration

    def __hash__(self):
        return hash((self.title, self.year, self.duration))
