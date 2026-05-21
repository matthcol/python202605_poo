# module moviepyd

from pydantic import BaseModel, Field


class Movie(BaseModel):
    """Represents a cinema movie with its main characteristicts.

    Example:
        movie = Movie(title='E.T.', year=1982, duration=125)
    """

    title: str
    year: int
    duration: int | None = None
    synopsis: str | None = Field(default=None, repr=False, exclude=True)

    def __str__(self):
        return f"{self.title} ({self.year})"

