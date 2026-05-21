from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session

DATABASE_URL = "postgresql+psycopg2://movies:movies@localhost:5432/movies"
engine = create_engine(DATABASE_URL)


class Base(DeclarativeBase):
    pass


class Movie(Base):
    __tablename__ = "movie"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    year: Mapped[int]
    duration: Mapped[int | None]


def get_session():
    with Session(engine) as session:
        yield session