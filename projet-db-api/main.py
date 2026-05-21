from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.orm import Session

from db import Movie, get_session

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DbSession = Annotated[Session, Depends(get_session)]


class MovieCreate(BaseModel):
    title: str
    year: int
    duration: int | None = None


class MovieResponse(BaseModel):
    id: int
    title: str
    year: int
    duration: int | None

    model_config = {"from_attributes": True}


@app.post("/movie", response_model=MovieResponse)
def create_movie(data: MovieCreate, session: DbSession):
    movie = Movie(**data.model_dump())
    session.add(movie)
    session.commit()
    session.refresh(movie)
    return movie


@app.get("/movie/by_year/{year}", response_model=list[MovieResponse])
def get_movies_by_year(year: int, session: DbSession):
    return session.scalars(select(Movie).where(Movie.year == year)).all()


@app.get("/movie/by_title", response_model=list[MovieResponse])
def get_movies_by_title(title: str, session: DbSession):
    return session.scalars(select(Movie).where(Movie.title == title)).all()
