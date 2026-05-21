# module movie

from dataclasses import dataclass, field

# NB: classe moderne :
# - dataclasse de python 3.8+
# - pydantic

@dataclass
class Movie:
    """Represents a cinema movie with its main characteristicts.

    Example: 
        movie = Movie('E.T.', 1982, duration=125)
    """

    title: str
    year: int
    duration: int | None = None
    synopsis: str | None = field(default=None, repr=False, compare=False)

    # implementation de la builtin str()
    def __str__(self):
        return f"{self.title} ({self.year})"